"""Graph representation: an undirected, unweighted graph stored as an adjacency list."""
import json
from pathlib import Path


class Graph:
    def __init__(self):
        self.adj = {}  # node name -> set of neighbouring node names

    def add_node(self, name):
        self.adj.setdefault(name, set())

    def add_edge(self, a, b):
        """Add a two-way connection (roads/walkways can be used in both directions)."""
        self.add_node(a)
        self.add_node(b)
        self.adj[a].add(b)
        self.adj[b].add(a)

    def neighbors(self, name):
        return sorted(self.adj[name])  # sorted -> deterministic, repeatable output

    def nodes(self):
        return sorted(self.adj)

    def has_edge(self, a, b):
        return a in self.adj and b in self.adj[a]

    def is_valid_route(self, route):
        """A route is valid only if every consecutive pair has an edge."""
        return bool(route) and all(self.has_edge(a, b) for a, b in zip(route, route[1:]))


def load_graph(path=None):
    path = Path(path) if path else Path(__file__).parent / "data" / "graph.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    g = Graph()
    for n in data["nodes"]:
        g.add_node(n)
    for a, b in data["edges"]:
        g.add_edge(a, b)
    return g, data.get("municipality", "Unknown municipality")
