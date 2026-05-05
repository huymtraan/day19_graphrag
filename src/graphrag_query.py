from __future__ import annotations

import argparse
import json
import re
from typing import Any

from neo4j import GraphDatabase
from openai import OpenAI

from config import load_settings


ENTITY_PROMPT = """Extract the main named entity from the question for graph lookup.
Return strict JSON: {"entity":"..."}
Prefer company/product/person names. Return an empty string if none.
"""


ANSWER_PROMPT = """Answer using only the graph context. If the context is insufficient, say so briefly.
Mention the key graph facts used. Keep the answer concise."""


def extract_entity(client: OpenAI, model: str, question: str) -> str:
    response = client.chat.completions.create(
        model=model,
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": ENTITY_PROMPT},
            {"role": "user", "content": question},
        ],
    )
    data = json.loads(response.choices[0].message.content or '{"entity":""}')
    return str(data.get("entity", "")).strip()


def fallback_entity(question: str) -> str:
    known = [
        "Microsoft",
        "Google",
        "Alphabet",
        "Apple",
        "Meta",
        "Facebook",
        "Amazon",
        "OpenAI",
        "Nvidia",
        "Tesla",
        "YouTube",
        "Android",
        "LinkedIn",
        "GitHub",
        "Waymo",
    ]
    lower = question.lower()
    for entity in known:
        if entity.lower() in lower:
            return entity
    match = re.search(r"\b[A-Z][A-Za-z0-9]+(?:\s+[A-Z][A-Za-z0-9]+)*\b", question)
    return match.group(0) if match else ""


def fetch_graph_context(driver: Any, database: str, entity: str, limit: int = 80) -> list[dict]:
    query = """
    MATCH (start:Entity)
    WHERE toLower(start.name) CONTAINS toLower($entity)
       OR toLower($entity) CONTAINS toLower(start.name)
    MATCH path=(start)-[*1..2]-(neighbor:Entity)
    WITH relationships(path) AS rels
    UNWIND rels AS r
    WITH DISTINCT startNode(r) AS s, type(r) AS relation, endNode(r) AS o, r AS rel
    RETURN s.name AS subject, relation, o.name AS object,
           rel.evidence AS evidence, rel.source AS source, rel.chunk_id AS chunk_id
    LIMIT $limit
    """
    with driver.session(database=database) as session:
        return [dict(record) for record in session.run(query, entity=entity, limit=limit)]


def textualize(rows: list[dict]) -> str:
    lines = []
    for row in rows:
        fact = f"- ({row['subject']})-[{row['relation']}]->({row['object']})"
        if row.get("evidence"):
            fact += f" | evidence: {row['evidence']}"
        lines.append(fact)
    return "\n".join(lines)


def answer_question(question: str) -> dict:
    settings = load_settings()
    client = OpenAI(api_key=settings["openai_api_key"])
    entity = extract_entity(client, settings["openai_model"], question) or fallback_entity(question)
    driver = GraphDatabase.driver(
        settings["neo4j_uri"],
        auth=(settings["neo4j_user"], settings["neo4j_password"]),
    )
    rows = fetch_graph_context(driver, settings["neo4j_database"], entity)
    driver.close()

    context = textualize(rows)
    response = client.chat.completions.create(
        model=settings["openai_model"],
        temperature=0,
        messages=[
            {"role": "system", "content": ANSWER_PROMPT},
            {"role": "user", "content": f"Question: {question}\n\nGraph context:\n{context}"},
        ],
    )
    usage = response.usage.model_dump() if response.usage else {}
    return {
        "question": question,
        "entity": entity,
        "answer": response.choices[0].message.content or "",
        "context_fact_count": len(rows),
        "context": rows,
        "usage": usage,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Ask a question with Neo4j GraphRAG.")
    parser.add_argument("question")
    args = parser.parse_args()
    result = answer_question(args.question)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
