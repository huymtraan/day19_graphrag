from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config import project_path


QUESTIONS = [
    ("q01", "Which five firms are most commonly denoted by Big Tech?", "Microsoft Apple Alphabet Google Amazon Meta"),
    ("q02", "Which companies are part of the Big Five tech companies?", "Microsoft Apple Alphabet Amazon Meta"),
    ("q03", "Which Big Tech company is the parent company of Google?", "Alphabet Google"),
    ("q04", "Which Google services are mentioned in the corpus?", "Google Search YouTube Gmail Chrome Google Maps Android Google Drive Google Cloud"),
    ("q05", "Which companies are described as a digital advertising duopoly?", "Google Meta"),
    ("q06", "Which cloud platforms are compared in the corpus?", "Google Cloud Amazon Web Services Microsoft Azure"),
    ("q07", "Which company reached a market capitalization of one trillion dollars in January 2020?", "Alphabet"),
    ("q08", "Which Alphabet subsidiary launched robotaxi services?", "Waymo Alphabet"),
    ("q09", "Which company designs and sells the iPhone and Mac computers?", "Apple iPhone Mac"),
    ("q10", "Which company operates AWS?", "Amazon Web Services Amazon"),
    ("q11", "Which company was founded by Steve Jobs and Steve Wozniak?", "Apple Steve Jobs Steve Wozniak"),
    ("q12", "Which Apple product line replaced the Apple II series?", "Macintosh Apple II"),
    ("q13", "Which Apple leader returned to the company in the late 1990s?", "Steve Jobs Apple"),
    ("q14", "Which Apple device is described as central to its later success?", "iPhone Apple"),
    ("q15", "Which companies dominated information technology in the late 20th century?", "IBM Microsoft Apple"),
    ("q16", "Which company is associated with the App Store, iCloud, and Apple Music?", "Apple App Store iCloud Apple Music"),
    ("q17", "Which company is associated with Android?", "Google Android"),
    ("q18", "Which company is associated with Sycamore and quantum supremacy?", "Google Sycamore"),
    ("q19", "Which companies are sometimes added to expanded Big Tech groupings?", "Netflix Nvidia Tesla X Corp"),
    ("q20", "Which companies are associated with FAANG or Magnificent Seven style groupings?", "Big Tech Netflix Nvidia Tesla"),
]


def normalize(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def grade(text: str, expected: str) -> str:
    text_l = normalize(text)
    terms = [term for term in normalize(expected).split() if len(term) > 3]
    if not terms:
        return "needs_review"
    hits = sum(1 for term in set(terms) if term in text_l)
    return "likely_correct" if hits >= max(1, min(3, len(set(terms)) // 3)) else "needs_review"


def flat_retrieve(question: str, chunks: list[dict], top_k: int = 3) -> list[dict]:
    texts = [chunk["text"] for chunk in chunks]
    vectorizer = TfidfVectorizer(stop_words="english", max_features=40000)
    matrix = vectorizer.fit_transform(texts + [question])
    scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
    ranked = scores.argsort()[::-1][:top_k]
    return [{**chunks[int(idx)], "score": float(scores[int(idx)])} for idx in ranked]


def graph_facts(question: str, triples: list[dict], limit: int = 8) -> list[dict]:
    q = normalize(question)
    scored = []
    for triple in triples:
        blob = normalize(" ".join([triple["subject"], triple["relation"], triple["object"], triple.get("evidence", "")]))
        score = sum(1 for term in q.split() if len(term) > 3 and term in blob)
        if score:
            scored.append((score, triple))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [item[1] for item in scored[:limit]]


def fact_line(triple: dict) -> str:
    return f"({triple['subject']})-[{triple['relation']}]->({triple['object']})"


def main() -> None:
    chunks = json.loads(project_path("data/processed/chunks.json").read_text(encoding="utf-8"))
    triples = json.loads(project_path("data/processed/triples.json").read_text(encoding="utf-8"))
    rows = []
    for qid, question, expected in QUESTIONS:
        flat = flat_retrieve(question, chunks)
        facts = graph_facts(question, triples)
        flat_answer = " | ".join(f"{item['title']}:{item['chunk_id']}" for item in flat)
        graph_answer = " ; ".join(fact_line(item) for item in facts)
        rows.append(
            {
                "id": qid,
                "question": question,
                "expected_keywords": expected,
                "flat_rag_result": flat_answer,
                "graphrag_result": graph_answer,
                "flat_grade": grade(" ".join(item["text"] for item in flat), expected),
                "graph_grade": grade(graph_answer, expected),
                "graph_fact_count": len(facts),
            }
        )

    csv_path = project_path("data/outputs/benchmark_results.csv")
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    md_lines = [
        "# Basic Benchmark Results",
        "",
        "This basic benchmark compares TF-IDF Flat RAG retrieval with graph facts extracted for GraphRAG.",
        "Grades are heuristic and should be manually reviewed before final presentation.",
        "",
        "| ID | Question | Flat RAG | GraphRAG | Graph Facts |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        md_lines.append(
            f"| {row['id']} | {row['question']} | {row['flat_grade']} | {row['graph_grade']} | {row['graph_fact_count']} |"
        )
    md_lines.append("")
    for row in rows:
        md_lines.extend(
            [
                f"## {row['id']}. {row['question']}",
                "",
                f"Expected keywords: `{row['expected_keywords']}`",
                "",
                f"Flat RAG result: {row['flat_rag_result']}",
                "",
                f"GraphRAG result: {row['graphrag_result'] or 'No graph facts found.'}",
                "",
            ]
        )
    md_path = project_path("reports/benchmark_results.md")
    md_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"Wrote {csv_path}")
    print(f"Wrote {md_path}")


if __name__ == "__main__":
    main()
