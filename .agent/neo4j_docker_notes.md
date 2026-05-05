# Neo4j Docker Notes For Lab Day 19

## What Neo4j Is Used For

Neo4j is the graph database for this lab. We store extracted knowledge triples as:

```text
(subject)-[RELATION]->(object)
```

Example:

```text
(OpenAI)-[:FOUNDED_BY]->(Sam Altman)
```

GraphRAG uses these graph links to answer multi-hop questions better than plain vector search.

## Important Ports

Neo4j commonly uses these ports:

| Port | Purpose | Used by |
| --- | --- | --- |
| `7474` | Neo4j Browser over HTTP | Your web browser |
| `7473` | Neo4j Browser over HTTPS | Your web browser |
| `7687` | Bolt database protocol | Python Neo4j driver |

For this project, the most important port for the app is `7687`.

If Docker Desktop shows something like:

```text
55000:7473
```

that means host port `55000` maps to container port `7473`. This only opens the browser UI. It does not let Python connect unless `7687` is also mapped.

## Recommended Container Command

Use this command to create a clean Neo4j container with both Browser and Bolt exposed:

```bash
docker run \
  --name Day19-GraphRAG \
  -p 7474:7474 \
  -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/day19neo4j \
  -d neo4j:latest
```

Then open:

```text
http://localhost:7474
```

Login:

```text
username: neo4j
password: day19neo4j
```

## If A Broken Container Already Exists

If the container was created without port `7687`, remove and recreate it:

```bash
docker stop Day19-GraphRAG
docker rm Day19-GraphRAG
```

Then run the recommended `docker run` command above.

## Matching `.env`

The project `.env` should match the Docker command:

```env
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=day19neo4j
NEO4J_DATABASE=neo4j
```

If you change the password in Docker, update `NEO4J_PASSWORD` too.

## Quick Checks

List running containers:

```bash
docker ps
```

Expected ports should include:

```text
0.0.0.0:7474->7474/tcp
0.0.0.0:7687->7687/tcp
```

If `7687` is missing, Python cannot connect to Neo4j.
