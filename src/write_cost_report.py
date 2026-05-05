from __future__ import annotations

import argparse
import json
import time

from config import project_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Write a short cost/time report.")
    parser.add_argument("--chunks", default="data/processed/chunks.json")
    parser.add_argument("--triples", default="data/processed/triples.json")
    parser.add_argument("--usage", default="data/processed/extraction_usage.json")
    parser.add_argument("--output", default="reports/cost_analysis.md")
    args = parser.parse_args()

    chunks = json.loads(project_path(args.chunks).read_text(encoding="utf-8"))
    triples = json.loads(project_path(args.triples).read_text(encoding="utf-8"))
    usage = json.loads(project_path(args.usage).read_text(encoding="utf-8"))
    usage_rows = usage.get("usage", [])
    prompt_tokens = sum(row.get("prompt_tokens", 0) or 0 for row in usage_rows)
    completion_tokens = sum(row.get("completion_tokens", 0) or 0 for row in usage_rows)
    total_tokens = sum(row.get("total_tokens", 0) or 0 for row in usage_rows)

    lines = [
        "# Cost And Time Analysis",
        "",
        f"Generated at: {time.strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "## Indexing Summary",
        "",
        f"- Chunks processed: {usage.get('chunk_count', len(chunks))}",
        f"- Triples extracted: {usage.get('triple_count', len(triples))}",
        f"- Extraction model: `{usage.get('model', 'unknown')}`",
        f"- Extraction elapsed seconds: {usage.get('elapsed_seconds', 'unknown')}",
        "",
        "## Token Usage",
        "",
        f"- Prompt tokens: {prompt_tokens}",
        f"- Completion tokens: {completion_tokens}",
        f"- Total tokens: {total_tokens}",
        "",
        "## Notes",
        "",
        "- Neo4j stores normalized entities and relationships extracted from the corpus.",
        "- GraphRAG answers use 1-hop to 2-hop graph neighborhoods.",
        "- Flat RAG baseline uses TF-IDF retrieval over the same chunks.",
        "- Manual review is still recommended for final correctness labels in the benchmark table.",
    ]
    output = project_path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
