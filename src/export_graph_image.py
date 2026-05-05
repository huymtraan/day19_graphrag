from __future__ import annotations

import argparse
import json
import os

os.environ.setdefault("MPLCONFIGDIR", "/private/tmp/matplotlib")

import matplotlib.pyplot as plt
import networkx as nx

from config import project_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Export a static knowledge graph image from triples.")
    parser.add_argument("--triples", default="data/processed/triples.json")
    parser.add_argument("--output", default="reports/knowledge_graph.png")
    parser.add_argument("--limit", type=int, default=90)
    args = parser.parse_args()

    triples = json.loads(project_path(args.triples).read_text(encoding="utf-8"))[: args.limit]
    graph = nx.DiGraph()
    for triple in triples:
        graph.add_node(triple["subject"])
        graph.add_node(triple["object"])
        graph.add_edge(triple["subject"], triple["object"], label=triple["relation"])

    plt.figure(figsize=(18, 12))
    pos = nx.spring_layout(graph, k=0.85, seed=42)
    nx.draw_networkx_nodes(graph, pos, node_size=900, node_color="#9fd3c7", edgecolors="#1f2933", linewidths=0.8)
    nx.draw_networkx_edges(graph, pos, arrows=True, arrowstyle="-|>", arrowsize=12, edge_color="#6b7280", width=0.8)
    nx.draw_networkx_labels(graph, pos, font_size=7)

    edge_labels = {(u, v): data["label"] for u, v, data in graph.edges(data=True)}
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels, font_size=5, label_pos=0.5)
    plt.axis("off")
    plt.tight_layout()

    output = project_path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output, dpi=180)
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
