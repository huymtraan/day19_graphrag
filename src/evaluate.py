from __future__ import annotations

import argparse
import csv
import json
import time
from pathlib import Path

from config import project_path
from flat_rag import answer_question as flat_answer
from graphrag_query import answer_question as graph_answer


BENCHMARK_QUESTIONS = [
    {
        "id": "q01",
        "question": "Which companies are commonly included in Big Tech?",
        "expected": "Microsoft, Apple, Alphabet/Google, Amazon, and Meta are core Big Tech companies.",
    },
    {
        "id": "q02",
        "question": "How is Alphabet related to Google and Waymo?",
        "expected": "Alphabet is Google's parent company and Waymo is an Alphabet subsidiary.",
    },
    {
        "id": "q03",
        "question": "Which company operates YouTube and what parent company is associated with it?",
        "expected": "Google operates YouTube; Google is under Alphabet.",
    },
    {
        "id": "q04",
        "question": "What are examples of Google's major services mentioned in the corpus?",
        "expected": "Google Search, Google Ads, YouTube, Gmail, Chrome, Google Maps, Android, Google Drive, Google Cloud.",
    },
    {
        "id": "q05",
        "question": "Which company acquired LinkedIn?",
        "expected": "Microsoft acquired LinkedIn.",
    },
    {
        "id": "q06",
        "question": "Which company acquired GitHub?",
        "expected": "Microsoft acquired GitHub.",
    },
    {
        "id": "q07",
        "question": "What is the relationship between Meta and Facebook?",
        "expected": "Meta Platforms is the company formerly/parent associated with Facebook.",
    },
    {
        "id": "q08",
        "question": "Which Big Tech companies are associated with digital advertising?",
        "expected": "Google/Alphabet and Meta are described as a digital advertising duopoly.",
    },
    {
        "id": "q09",
        "question": "Which companies are associated with cloud platforms in the Big Tech article?",
        "expected": "Amazon Web Services, Microsoft Azure, and Google Cloud Platform.",
    },
    {
        "id": "q10",
        "question": "Which company designs and sells the iPhone and Mac computers?",
        "expected": "Apple.",
    },
    {
        "id": "q11",
        "question": "Which company is associated with AWS?",
        "expected": "Amazon operates Amazon Web Services.",
    },
    {
        "id": "q12",
        "question": "Which Google-related acquisition list belongs to Alphabet?",
        "expected": "Alphabet's merger/acquisition list covers Alphabet/Google acquisitions.",
    },
    {
        "id": "q13",
        "question": "Which company is connected to Android?",
        "expected": "Google is associated with Android.",
    },
    {
        "id": "q14",
        "question": "Which company is connected to Microsoft Azure?",
        "expected": "Microsoft is associated with Azure.",
    },
    {
        "id": "q15",
        "question": "Which companies were dominant in information technology in the late 20th century?",
        "expected": "IBM, Microsoft, and Apple.",
    },
    {
        "id": "q16",
        "question": "Which company reached a one trillion dollar market capitalization in January 2020 according to the corpus?",
        "expected": "Alphabet reached $1 trillion market capitalization in January 2020.",
    },
    {
        "id": "q17",
        "question": "Which company is associated with quantum supremacy through Sycamore?",
        "expected": "Google/Alphabet announced Sycamore achieved quantum supremacy.",
    },
    {
        "id": "q18",
        "question": "Which company is associated with robotaxi services through Waymo?",
        "expected": "Alphabet/Waymo.",
    },
    {
        "id": "q19",
        "question": "Which company acquired Skype?",
        "expected": "Microsoft acquired Skype.",
    },
    {
        "id": "q20",
        "question": "Which companies are often expanded into FAANG or Magnificent Seven groupings?",
        "expected": "Big Tech plus companies such as Netflix, Nvidia, Tesla, or similar expanded grouping members.",
    },
]


def heuristic_grade(answer: str, expected: str) -> str:
    answer_l = answer.lower()
    terms = [term.strip(" .,/$").lower() for term in expected.replace("/", " ").replace(",", " ").split()]
    terms = [term for term in terms if len(term) > 3]
    if not terms:
        return "needs_review"
    hits = sum(1 for term in set(terms) if term in answer_l)
    return "likely_correct" if hits >= max(1, min(3, len(set(terms)) // 3)) else "needs_review"


def run(output_csv: Path, output_md: Path) -> None:
    rows = []
    for item in BENCHMARK_QUESTIONS:
        question = item["question"]
        print(f"Evaluating {item['id']}: {question}")

        start = time.time()
        flat = flat_answer(question)
        flat_latency = round(time.time() - start, 2)

        start = time.time()
        graph = graph_answer(question)
        graph_latency = round(time.time() - start, 2)

        rows.append(
            {
                "id": item["id"],
                "question": question,
                "expected": item["expected"],
                "flat_answer": flat["answer"],
                "graph_answer": graph["answer"],
                "flat_grade": heuristic_grade(flat["answer"], item["expected"]),
                "graph_grade": heuristic_grade(graph["answer"], item["expected"]),
                "flat_latency_seconds": flat_latency,
                "graph_latency_seconds": graph_latency,
                "graph_entity": graph["entity"],
                "graph_context_fact_count": graph["context_fact_count"],
                "flat_usage": json.dumps(flat.get("usage", {})),
                "graph_usage": json.dumps(graph.get("usage", {})),
            }
        )

    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with output_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    lines = ["# Benchmark Results", ""]
    lines.append("| ID | Question | Flat grade | Graph grade | Graph entity | Graph facts |")
    lines.append("| --- | --- | --- | --- | --- | --- |")
    for row in rows:
        lines.append(
            f"| {row['id']} | {row['question']} | {row['flat_grade']} | {row['graph_grade']} | {row['graph_entity']} | {row['graph_context_fact_count']} |"
        )
    lines.append("")
    for row in rows:
        lines.extend(
            [
                f"## {row['id']}. {row['question']}",
                "",
                f"Expected: {row['expected']}",
                "",
                f"Flat RAG: {row['flat_answer']}",
                "",
                f"GraphRAG: {row['graph_answer']}",
                "",
            ]
        )
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {output_csv}")
    print(f"Wrote {output_md}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate Flat RAG vs GraphRAG on 20 questions.")
    parser.add_argument("--csv", default="data/outputs/benchmark_results.csv")
    parser.add_argument("--md", default="reports/benchmark_results.md")
    args = parser.parse_args()
    run(project_path(args.csv), project_path(args.md))


if __name__ == "__main__":
    main()
