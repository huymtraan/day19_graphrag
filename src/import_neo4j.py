from __future__ import annotations

import argparse
import json
import re

from neo4j import GraphDatabase

from config import load_settings, project_path


def entity_key(name: str) -> str:
    return re.sub(r"\s+", " ", name.strip()).lower()


def import_triples(triples: list[dict], clear: bool = False) -> None:
    settings = load_settings()
    driver = GraphDatabase.driver(
        settings["neo4j_uri"],
        auth=(settings["neo4j_user"], settings["neo4j_password"]),
    )
    database = settings["neo4j_database"]

    with driver.session(database=database) as session:
        if clear:
            session.run("MATCH (n) DETACH DELETE n")
        session.run("CREATE CONSTRAINT entity_key IF NOT EXISTS FOR (e:Entity) REQUIRE e.key IS UNIQUE")
        session.run("CREATE INDEX entity_name IF NOT EXISTS FOR (e:Entity) ON (e.name)")

        for triple in triples:
            relation = re.sub(r"[^A-Z0-9_]", "_", triple["relation"].upper())
            params = {
                "subject_key": entity_key(triple["subject"]),
                "subject": triple["subject"],
                "subject_type": triple.get("subject_type", "Other"),
                "object_key": entity_key(triple["object"]),
                "object": triple["object"],
                "object_type": triple.get("object_type", "Other"),
                "evidence": triple.get("evidence", ""),
                "source": triple.get("source", ""),
                "chunk_id": triple.get("chunk_id", ""),
                "doc_id": triple.get("doc_id", ""),
                "confidence": float(triple.get("confidence", 0.7) or 0.7),
            }
            session.run(
                f"""
                MERGE (s:Entity {{key: $subject_key}})
                SET s.name = $subject, s.type = $subject_type
                MERGE (o:Entity {{key: $object_key}})
                SET o.name = $object, o.type = $object_type
                MERGE (s)-[r:{relation} {{chunk_id: $chunk_id, object_key: $object_key}}]->(o)
                SET r.evidence = $evidence,
                    r.source = $source,
                    r.doc_id = $doc_id,
                    r.confidence = $confidence
                """,
                **params,
            )

        summary = session.run(
            "MATCH (n:Entity) WITH count(n) AS nodes MATCH ()-[r]->() RETURN nodes, count(r) AS relationships"
        ).single()
        print(f"Neo4j graph: {summary['nodes']} nodes, {summary['relationships']} relationships")
    driver.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Import extracted triples into Neo4j.")
    parser.add_argument("--triples", default="data/processed/triples.json")
    parser.add_argument("--clear", action="store_true")
    args = parser.parse_args()

    triples = json.loads(project_path(args.triples).read_text(encoding="utf-8"))
    import_triples(triples, clear=args.clear)


if __name__ == "__main__":
    main()
