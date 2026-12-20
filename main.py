"""Municipality Route Finder - console application.

Run interactively:   python main.py
Run one query:       python main.py "Municipal Hall" "UEP Library" 1
"""
import sys

from algorithms import ALGORITHMS
from graph import load_graph


def resolve_location(text, graph):
    """Accept a list number or a name (case-insensitive). Return the node or None."""
    names = graph.nodes()
    text = text.strip()
    if text.isdigit() and 1 <= int(text) <= len(names):
        return names[int(text) - 1]
    for n in names:
        if n.lower() == text.lower():
            return n
    return None


def show_locations(graph):
    print("Available locations:")
    for i, n in enumerate(graph.nodes(), 1):
        print(f"  {i:2}. {n}")


def ask_location(prompt, graph):
    while True:
        value = input(prompt)
        if value.strip().lower() in ("q", "quit", "exit"):
            print("Goodbye!")
            raise SystemExit
        node = resolve_location(value, graph)
        if node:
            return node
        print(f"Unknown location: '{value.strip()}'. Enter a name or number from the list above.")


def ask_algorithm():
    print("Choose an algorithm:")
    for key, (name, _) in ALGORITHMS.items():
        print(f"  {key}. {name}")
    while True:
        choice = input("> ").strip()
        if choice in ALGORITHMS:
            return ALGORITHMS[choice]
        print("Invalid choice. Enter 1 for BFS or 2 for DFS.")


def run_search(graph, start, goal, algo_name, algo):
    route, visited = algo(graph, start, goal)
    if route is None:
        print(f"\nNo route exists between {start} and {goal}.")
        return
    print("\nRoute found:")
    print(" -> ".join(route))
    print(f"({algo_name}: {len(route) - 1} edges, {visited} locations explored)")


def run_once(graph, start_txt, goal_txt, algo_key):
    start = resolve_location(start_txt, graph)
    goal = resolve_location(goal_txt, graph)
    for txt, node in ((start_txt, start), (goal_txt, goal)):
        if node is None:
            print(f"Unknown location: '{txt}'.")
            return 1
    if algo_key not in ALGORITHMS:
        print("Invalid algorithm. Use 1 (BFS) or 2 (DFS).")
        return 1
    name, algo = ALGORITHMS[algo_key]
    run_search(graph, start, goal, name, algo)
    return 0


def main():
    graph, municipality = load_graph()
    if len(sys.argv) == 4:
        return run_once(graph, *sys.argv[1:4])

    print(f"=== Route Finder: {municipality} ===\n")
    show_locations(graph)
    while True:
        print()
        start = ask_location("Starting point: ", graph)
        goal = ask_location("Destination: ", graph)
        name, algo = ask_algorithm()
        run_search(graph, start, goal, name, algo)
        again = input("\nSearch again? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            return 0


if __name__ == "__main__":
    sys.exit(main())

