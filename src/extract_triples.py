from __future__ import annotations

import argparse
import json
import re
import time
from pathlib import Path
from typing import Any

from openai import OpenAI

from config import load_settings, project_path


SYSTEM_PROMPT = """You extract knowledge graph triples from technology-company text.
Return strict JSON only, with this shape:
{"triples":[{"subject":"...","relation":"...","object":"...","subject_type":"Company|Person|Product|Service|Technology|Event|Industry|Place|Other","object_type":"Company|Person|Product|Service|Technology|Event|Industry|Place|Other","evidence":"short quote or paraphrase from text","confidence":0.0}]}

Rules:
- Extract factual relations useful for GraphRAG: founded_by, founded_in, parent_company_of, acquired, acquired_by, created_product, operates_service, competes_with, partner_of, subsidiary_of, led_by, located_in, invests_in, market_segment, milestone.
- Normalize relation names to uppercase snake case.
- Keep subjects/objects concise named entities.
- Skip references, citation-only text, and vague claims.
- Prefer 4-10 high-signal triples per chunk.
"""


def parse_json_object(text: str) -> dict[str, Any]:
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?", "", text)
        text = re.sub(r"```$", "", text).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, flags=re.S)
        if not match:
            raise
        return json.loads(match.group(0))


def clean_relation(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9]+", "_", value.strip()).strip("_").upper()
    return value or "RELATED_TO"


def normalize_triple(raw: dict[str, Any], chunk: dict[str, Any]) -> dict[str, Any] | None:
    subject = str(raw.get("subject", "")).strip()
    obj = str(raw.get("object", "")).strip()
    relation = clean_relation(str(raw.get("relation", "RELATED_TO")))
    if not subject or not obj or subject.lower() == obj.lower():
        return None
    return {
        "subject": subject,
        "relation": relation,
        "object": obj,
        "subject_type": str(raw.get("subject_type", "Other")).strip() or "Other",
        "object_type": str(raw.get("object_type", "Other")).strip() or "Other",
        "evidence": str(raw.get("evidence", "")).strip(),
        "confidence": float(raw.get("confidence", 0.7) or 0.7),
        "chunk_id": chunk["chunk_id"],
        "doc_id": chunk["doc_id"],
        "source": chunk["source"],
    }


def extract_for_chunk(client: OpenAI, model: str, chunk: dict[str, Any]) -> tuple[list[dict], dict]:
    response = client.chat.completions.create(
        model=model,
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Document title: {chunk['title']}\nChunk id: {chunk['chunk_id']}\n\nText:\n{chunk['text']}",
            },
        ],
    )
    content = response.choices[0].message.content or "{}"
    data = parse_json_object(content)
    triples = []
    for raw in data.get("triples", []):
        triple = normalize_triple(raw, chunk)
        if triple:
            triples.append(triple)
    usage = response.usage.model_dump() if response.usage else {}
    return triples, usage


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract KG triples with OpenAI.")
    parser.add_argument("--chunks", default="data/processed/chunks.json")
    parser.add_argument("--output", default="data/processed/triples.json")
    parser.add_argument("--usage-output", default="data/processed/extraction_usage.json")
    parser.add_argument("--limit", type=int, default=0, help="0 means all chunks.")
    parser.add_argument("--resume", action="store_true", help="Skip chunks already present in the output file.")
    parser.add_argument("--sleep", type=float, default=0.1)
    args = parser.parse_args()

    settings = load_settings()
    if not settings["openai_api_key"]:
        raise RuntimeError("OPENAI_API_KEY is missing in .env")

    chunks = json.loads(project_path(args.chunks).read_text(encoding="utf-8"))
    if args.limit:
        chunks = chunks[: args.limit]

    client = OpenAI(api_key=settings["openai_api_key"], timeout=60)
    output = project_path(args.output)
    usage_output = project_path(args.usage_output)
    triples: list[dict] = []
    usage_rows: list[dict] = []

    if args.resume and output.exists():
        triples = json.loads(output.read_text(encoding="utf-8"))
        processed = {triple["chunk_id"] for triple in triples}
        chunks = [chunk for chunk in chunks if chunk["chunk_id"] not in processed]
        print(f"Resume mode: loaded {len(triples)} existing triples; {len(chunks)} chunks left", flush=True)
    else:
        processed = set()

    if args.resume and usage_output.exists():
        old_usage = json.loads(usage_output.read_text(encoding="utf-8"))
        usage_rows = old_usage.get("usage", [])

    started = time.time()
    for index, chunk in enumerate(chunks, 1):
        extracted, usage = extract_for_chunk(client, settings["openai_model"], chunk)
        triples.extend(extracted)
        usage_rows.append({"chunk_id": chunk["chunk_id"], "triple_count": len(extracted), **usage})
        print(f"[{index}/{len(chunks)}] {chunk['chunk_id']} -> {len(extracted)} triples", flush=True)
        time.sleep(args.sleep)

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(triples, ensure_ascii=False, indent=2), encoding="utf-8")
    usage_output.write_text(
        json.dumps(
            {
                "model": settings["openai_model"],
                "chunk_count": len(chunks),
                "triple_count": len(triples),
                "elapsed_seconds": round(time.time() - started, 2),
                "usage": usage_rows,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Wrote {len(triples)} triples to {output}")
    print(f"Wrote usage to {usage_output}")


if __name__ == "__main__":
    main()
