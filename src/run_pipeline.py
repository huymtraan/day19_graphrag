from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = ROOT / ".venv" / "bin" / "python"


def run(args: list[str]) -> None:
    print("+", " ".join(args))
    subprocess.run(args, cwd=ROOT, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Lab Day 19 GraphRAG pipeline.")
    parser.add_argument("--max-chunks", type=int, default=80)
    parser.add_argument("--skip-extract", action="store_true")
    parser.add_argument("--skip-eval", action="store_true")
    args = parser.parse_args()

    py = str(PYTHON if PYTHON.exists() else Path(sys.executable))
    run([py, "src/chunk_corpus.py", "--max-chunks", str(args.max_chunks)])
    if not args.skip_extract:
        run([py, "src/extract_triples.py"])
    run([py, "src/import_neo4j.py", "--clear"])
    run([py, "src/write_cost_report.py"])
    if not args.skip_eval:
        run([py, "src/evaluate.py"])


if __name__ == "__main__":
    main()
