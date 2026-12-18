"""Graph loading and display helpers."""

import json
from pathlib import Path


def load_graph(file_path):
    """Load an undirected adjacency-list graph from a JSON file."""
    path = Path(file_path)
    if not path.exists():
        # Also support running this module from another working directory.
        path = Path(__file__).parent / file_path

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    locations = data["locations"]
    graph = {name: [] for name in locations}

    for edge in data["connections"]:
        first, second = edge
        if first not in graph or second not in graph:
            raise ValueError(f"Unknown location in connection: {edge}")
        if second not in graph[first]:
            graph[first].append(second)
        if first not in graph[second]:
            graph[second].append(first)

    return graph, data.get("model_notes", [])


def display_locations(graph):
    print("AVAILABLE LOCATIONS")
    print("-" * 58)
    for number, location in enumerate(graph, start=1):
        print(f"{number:>2}. {location}")
    print("-" * 58)
