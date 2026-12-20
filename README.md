# Municipality Route Finder

A console application that models part of a municipality as a graph and finds a route between two locations using **BFS** or **DFS** (both written from scratch, no pathfinding libraries).

## 1. Municipality and area modeled

**Catarman, Northern Samar**, a simplified model of the town center and the area around the university campus (UEP).

**What the model represents**
- Each **node** is a landmark, public building, school, junction, or park.
- Each **edge** is a road or walkway directly connecting two locations.

**Assumptions**
- This is a *simplified* map, not a surveyed one. Locations are real *types* of places in a town center, and the connections are approximate, chosen to give the algorithms several routes to explore.
- All roads are two-way (undirected edges).
- Edges are unweighted: every connection counts as one step, regardless of real distance.
- `Barangay Hall East` and `Barangay Chapel East` are connected to each other but to nothing else, representing an outlying area with no road link in this model. This is what lets us demonstrate the "no route exists" case.

## 2. The graph

- **21 locations** (nodes) and **26 connections** (edges). Data is in `data/graph.json`.
- Stored as an **adjacency list**: a dictionary mapping each location to the set of its neighbours (`graph.py`). Every edge is added in both directions.
- To model a different area, edit `data/graph.json`. No code changes needed.

## 3. Algorithms (`algorithms.py`)

| | BFS | DFS |
|---|---|---|
| Data structure | Queue (`collections.deque`) | Stack (Python list) |
| Idea | Explore all neighbours, then their neighbours, level by level | Follow one branch as deep as possible, backtrack when stuck |
| Route quality | **Fewest edges, guaranteed** | A valid route, **not necessarily shortest** |
| How the route is built | `parent` map, walked backward from the goal | Each stack entry carries its path so far |

Both keep a visited record so they never loop, and both return `None` when the goal is unreachable. Neighbours are explored in alphabetical order, so output is repeatable.

## 4. How to run

Requires Python 3.8+ (no external packages).

```bash
python main.py                                   # interactive mode
python main.py "Municipal Hall" "UEP Library" 1  # one-shot: start, destination, 1=BFS / 2=DFS
python -m unittest discover -s tests -v          # run the tests
```

In interactive mode, you can type a location's **name** (any capitalization) or its **number** from the list. Type `q` at a location prompt to quit.

## 5. Example output

**BFS, successful route**
```
$ python main.py "Municipal Hall" "UEP Library" 1

Route found:
Municipal Hall -> Police Station -> District Hospital -> Airport Junction -> UEP Main Gate -> UEP Administration Building -> UEP Library
(BFS: 6 edges, 17 locations explored)
```

**DFS, successful route (same trip)**
```
$ python main.py "Municipal Hall" "UEP Library" 2

Route found:
Municipal Hall -> Police Station -> District Hospital -> Airport Junction -> Bus Terminal -> Pier -> Riverside Park -> Provincial Capitol -> Fire Station -> Public Plaza -> Parish Church -> Elementary School -> National High School -> Sports Complex -> UEP Library
(DFS: 14 edges, 16 locations explored)
```
DFS finds a valid but much longer route (14 edges vs 6), which shows why BFS is preferred for fewest-stops routes.

**No route exists**
```
$ python main.py "Municipal Hall" "Barangay Hall East" 1

No route exists between Municipal Hall and Barangay Hall East.
```

**Unknown location**
```
$ python main.py "Municipal Hall" "Atlantis" 1
Unknown location: 'Atlantis'.
```

**Interactive session**
```
Starting point: Atlantis
Unknown location: 'Atlantis'. Enter a name or number from the list above.
Starting point: Municipal Hall
Destination: Pier
Choose an algorithm:
  1. BFS
  2. DFS
> 1

Route found:
Municipal Hall -> Provincial Capitol -> Riverside Park -> Pier
(BFS: 3 edges, 7 locations explored)
```

## 6. How we tested

Automated tests in `tests/test_algorithms.py` (11 tests, all passing):

- Graph has at least 15 nodes and every edge works in both directions.
- BFS and DFS routes start at the start, end at the goal, and are **valid**: every consecutive pair has an edge (`Graph.is_valid_route`).
- On a small hand-made graph, BFS returns the shortest path.
- **Exhaustive check:** for *every* pair of locations in the real graph, BFS and DFS agree on whether a route exists, both routes are valid, and BFS is never longer than DFS.
- **No-route case:** searches from the main town to the disconnected `Barangay Hall East` return `None` for both algorithms.
- Edge cases: start equals destination; the isolated pair can still reach each other.
- Input handling: unknown names are rejected; names are case-insensitive; list numbers work.

We also ran the program manually for the demonstration cases shown above.

## 7. Project structure

```
main.py             console interface
graph.py            Graph class + JSON loader
algorithms.py       BFS and DFS
data/graph.json     municipality data (nodes and edges)
tests/              unit tests
CONTRIBUTIONS.md    record of each member's contributions
```


## Screenshots

Screenshots from running the app on a phone. These use different trips from the examples in section 5, so the numbers are different, but they come from the same program.

**BFS route:** Municipal Hall to UEP Main Gate (4 edges)

![BFS route](bfs-route.jpg)

**DFS route:** Provincial Capitol to Bus Terminal (7 edges)

![DFS route](dfs-route.jpg)

**No route exists:** Municipal Hall to Barangay Hall East

![No route](no-route.jpg)

**Unknown location:** an unknown name is rejected and the program asks again

![Unknown location](unknown-route.jpg)
