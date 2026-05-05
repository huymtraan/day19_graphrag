from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parents[1]


def load_settings() -> dict[str, str]:
    load_dotenv(ROOT_DIR / ".env")
    return {
        "openai_api_key": os.getenv("OPENAI_API_KEY", ""),
        "openai_model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        "neo4j_uri": os.getenv("NEO4J_URI", "bolt://localhost:7687"),
        "neo4j_user": os.getenv("NEO4J_USER", "neo4j"),
        "neo4j_password": os.getenv("NEO4J_PASSWORD", ""),
        "neo4j_database": os.getenv("NEO4J_DATABASE", "neo4j"),
        "raw_data_dir": os.getenv("RAW_DATA_DIR", "data/raw"),
        "processed_data_dir": os.getenv("PROCESSED_DATA_DIR", "data/processed"),
        "output_dir": os.getenv("OUTPUT_DIR", "data/outputs"),
    }


def project_path(path: str | Path) -> Path:
    path = Path(path)
    if path.is_absolute():
        return path
    return ROOT_DIR / path
