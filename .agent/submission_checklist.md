# Lab Day 19 Submission Checklist

## Current Basic Build Status

- Corpus converted from PDFs to text/json.
- Corpus chunked into `data/processed/chunks.json`.
- 292 LLM-extracted triples saved in `data/processed/triples.json`.
- Triples imported into Neo4j.
- Current Neo4j graph size: 224 nodes, 291 relationships.
- Basic 20-question benchmark generated.
- Static fallback graph image generated.

## Files To Submit

Submit these files/folders as the basic `.py` version:

- `src/`
- `requirements.txt`
- `data/processed/chunks.json`
- `data/processed/triples.json`
- `data/outputs/benchmark_results.csv`
- `reports/benchmark_results.md`
- `reports/cost_analysis.md`
- `reports/knowledge_graph.png`

Do not submit `.env`.

## Manual Screenshot Needed

Take a screenshot after Neo4j import is complete.

Open Neo4j Browser:

```text
http://localhost:7474
```

Login:

```text
username: neo4j
password: day19neo4j
```

Run this query:

```cypher
MATCH p=(n:Entity)-[r]->(m:Entity)
RETURN p
LIMIT 100;
```

Then switch to graph visualization mode and take a screenshot.

Suggested filename:

```text
reports/neo4j_graph_screenshot.png
```

## Optional Better Screenshot Query

For a cleaner graph around Big Tech and Apple:

```cypher
MATCH p=(n:Entity)-[r*1..2]-(m:Entity)
WHERE n.name IN ["Apple", "Alphabet", "Google", "Amazon", "Meta", "Microsoft"]
RETURN p
LIMIT 120;
```

## Re-run Commands

Use the virtual environment:

```bash
source .venv/bin/activate
```

Rebuild chunks:

```bash
python src/chunk_corpus.py --max-chunks 0
```

Re-import current triples into Neo4j:

```bash
python src/import_neo4j.py --clear
```

Regenerate basic benchmark:

```bash
python src/evaluate_basic.py
```

Regenerate cost report:

```bash
python src/write_cost_report.py
```
