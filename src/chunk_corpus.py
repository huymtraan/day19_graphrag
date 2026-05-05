from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from config import load_settings, project_path


STOP_SECTIONS = {
    "see also",
    "references",
    "sources",
    "external links",
    "further reading",
    "notes",
}


def normalize_text(text: str) -> str:
    text = text.replace("\x0c", "\n\n")
    text = re.sub(r"\[[0-9A-Za-z ,.-]+\]", "", text)
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def remove_reference_tail(text: str) -> str:
    lines = text.splitlines()
    kept: list[str] = []
    for line in lines:
        normalized = line.strip().lower()
        if normalized in STOP_SECTIONS:
            break
        kept.append(line)
    return "\n".join(kept).strip()


def load_documents(corpus_path: Path, raw_text_dir: Path) -> list[dict]:
    if corpus_path.exists():
        return json.loads(corpus_path.read_text(encoding="utf-8"))

    docs = []
    for path in sorted(raw_text_dir.glob("*.txt")):
        docs.append(
            {
                "id": path.stem,
                "title": path.stem.replace("_", " "),
                "source_txt": str(path),
                "text": path.read_text(encoding="utf-8", errors="replace"),
            }
        )
    return docs


def chunk_text(text: str, max_words: int = 420, overlap_words: int = 70) -> list[str]:
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks: list[str] = []
    current: list[str] = []
    current_words = 0

    for paragraph in paragraphs:
        words = paragraph.split()
        if current and current_words + len(words) > max_words:
            chunks.append("\n\n".join(current).strip())
            overlap = " ".join(" ".join(current).split()[-overlap_words:])
            current = [overlap] if overlap else []
            current_words = len(overlap.split())
        current.append(paragraph)
        current_words += len(words)

    if current:
        chunks.append("\n\n".join(current).strip())
    return chunks


def build_chunks(max_words: int, max_chunks: int | None = None) -> list[dict]:
    settings = load_settings()
    corpus_path = project_path("data/processed/wiki_pdf_corpus.json")
    raw_text_dir = project_path("data/raw/wiki_pdf_text")
    docs = load_documents(corpus_path, raw_text_dir)

    chunks: list[dict] = []
    for doc in docs:
        text = normalize_text(remove_reference_tail(doc["text"]))
        for idx, chunk in enumerate(chunk_text(text, max_words=max_words)):
            if len(chunk.split()) < 45:
                continue
            chunks.append(
                {
                    "chunk_id": f"{doc['id']}::chunk_{idx:03d}",
                    "doc_id": doc["id"],
                    "title": doc["title"],
                    "source": doc.get("source_pdf") or doc.get("source_txt", ""),
                    "text": chunk,
                }
            )
            if max_chunks and len(chunks) >= max_chunks:
                return chunks
    return chunks


def main() -> None:
    parser = argparse.ArgumentParser(description="Chunk converted PDF corpus for GraphRAG.")
    parser.add_argument("--max-words", type=int, default=420)
    parser.add_argument("--max-chunks", type=int, default=0, help="0 means no limit.")
    parser.add_argument("--output", default="data/processed/chunks.json")
    args = parser.parse_args()

    chunks = build_chunks(args.max_words, args.max_chunks or None)
    output = project_path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(chunks, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {len(chunks)} chunks to {output}")


if __name__ == "__main__":
    main()
