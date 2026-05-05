from __future__ import annotations

import argparse
import json

from openai import OpenAI
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config import load_settings, project_path


ANSWER_PROMPT = """Answer using only the retrieved text context. If the context is insufficient, say so briefly.
Keep the answer concise and mention the source titles used."""


def retrieve(question: str, chunks: list[dict], top_k: int = 5) -> list[dict]:
    texts = [chunk["text"] for chunk in chunks]
    vectorizer = TfidfVectorizer(stop_words="english", max_features=40000)
    matrix = vectorizer.fit_transform(texts + [question])
    scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
    ranked = scores.argsort()[::-1][:top_k]
    results = []
    for idx in ranked:
        item = dict(chunks[int(idx)])
        item["score"] = float(scores[int(idx)])
        results.append(item)
    return results


def answer_question(question: str, chunks_path: str = "data/processed/chunks.json") -> dict:
    settings = load_settings()
    chunks = json.loads(project_path(chunks_path).read_text(encoding="utf-8"))
    retrieved = retrieve(question, chunks)
    context = "\n\n".join(
        f"Source: {item['title']} | {item['chunk_id']}\n{item['text']}" for item in retrieved
    )
    client = OpenAI(api_key=settings["openai_api_key"])
    response = client.chat.completions.create(
        model=settings["openai_model"],
        temperature=0,
        messages=[
            {"role": "system", "content": ANSWER_PROMPT},
            {"role": "user", "content": f"Question: {question}\n\nRetrieved context:\n{context}"},
        ],
    )
    usage = response.usage.model_dump() if response.usage else {}
    return {
        "question": question,
        "answer": response.choices[0].message.content or "",
        "retrieved": [
            {"chunk_id": item["chunk_id"], "title": item["title"], "score": item["score"]} for item in retrieved
        ],
        "usage": usage,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Ask a question with TF-IDF Flat RAG baseline.")
    parser.add_argument("question")
    args = parser.parse_args()
    print(json.dumps(answer_question(args.question), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
