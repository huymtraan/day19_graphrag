# Cost And Time Analysis

Generated at: 2026-05-05 23:57:12

## Indexing Summary

- Chunks processed: 40
- Triples extracted: 292
- Extraction model: `gpt-4o-mini`
- Extraction elapsed seconds: 332.12

## Token Usage

- Prompt tokens: 28620
- Completion tokens: 21193
- Total tokens: 49813

## Notes

- Neo4j stores normalized entities and relationships extracted from the corpus.
- GraphRAG answers use 1-hop to 2-hop graph neighborhoods.
- Flat RAG baseline uses TF-IDF retrieval over the same chunks.
- Manual review is still recommended for final correctness labels in the benchmark table.