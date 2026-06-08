# Dijkstra Shortest Path in Python

This project contains a Python implementation of Dijkstra's shortest path algorithm. The program computes the minimum distance from a start node to every other node in a weighted directed graph, then prints the resulting distances and reconstructed paths.

## Algorithm Overview

Dijkstra's algorithm solves the single-source shortest path problem for graphs with non-negative edge weights.

Key concepts:

- **Graph representation**: The graph uses an adjacency list, where each node maps to its neighbors and their edge weights.
- **Priority queue**: A min-heap is used to always expand the node with the smallest known distance.
- **Relaxation**: Distances are updated whenever a shorter route to a neighbor is found.
- **Path reconstruction**: A predecessor map stores the previous node on the shortest path for each node.

## Why this algorithm?

Dijkstra's algorithm is efficient and widely used in navigation, routing, and network analysis. It is especially useful when edge weights are non-negative and we need the shortest path from one source to many destinations.

## Files

- `dijkstra_shortest_path.py`: The Python program that implements Dijkstra's algorithm.
- `README.md`: This explanation and usage guide.

## How the program works

1. Build a graph as a dictionary of dictionaries.
2. Initialize the distance of each node to infinity except the start node.
3. Use a min-heap to explore nodes in order of increasing distance.
4. For each visited node, attempt to relax edges to its neighbors.
5. When the heap completes, the algorithm has found the shortest distance to all reachable nodes.
6. Reconstruct the shortest path for each target node using the predecessor map.

## Example graph

The sample graph inside the program is:

- A -> B (5)
- A -> C (2)
- B -> C (1)
- B -> D (3)
- C -> B (2)
- C -> D (7)
- C -> E (4)
- D -> E (1)
- D -> F (5)
- E -> F (3)

## Usage

Run the program from the command line.

Example 1: Use the built-in sample graph and start from node `A`.

```powershell
python dijkstra_shortest_path.py --start A
```

Example 2: Use a custom graph stored in JSON format.

```json
{
  "A": {"B": 5, "C": 2},
  "B": {"D": 3},
  "C": {"B": 2, "D": 7}
}
```

Then run:

```powershell
python dijkstra_shortest_path.py --start A --graph-file custom_graph.json
```

## Output

The output shows the shortest distance and the full path from the start node to every node.

Example output using the sample graph:

```
A -> A: distance = 0.0, path = A
A -> B: distance = 4.0, path = A -> C -> B
A -> C: distance = 2.0, path = A -> C
A -> D: distance = 7.0, path = A -> C -> B -> D
A -> E: distance = 6.0, path = A -> C -> E
A -> F: distance = 9.0, path = A -> C -> E -> F
```

## Complexity

- Time complexity: `O((V + E) log V)` when using a binary heap, where `V` is the number of nodes and `E` is the number of edges.
- Space complexity: `O(V + E)` for storing distances, predecessors, and the graph.

## Notes

- The current implementation assumes all edge weights are non-negative.
- If the start node is missing from the graph, the program raises an error.
- Unreachable nodes are printed as "unreachable".
