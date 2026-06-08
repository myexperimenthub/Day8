import argparse
import heapq
import json
from typing import Dict, List, Tuple, Optional

Graph = Dict[str, Dict[str, float]]


def dijkstra(graph: Graph, start: str) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    """Compute shortest distances from start node to all other nodes in a weighted graph."""
    distances: Dict[str, float] = {node: float('inf') for node in graph}
    previous_nodes: Dict[str, Optional[str]] = {node: None for node in graph}
    distances[start] = 0.0

    priority_queue: List[Tuple[float, str]] = [(0.0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, previous_nodes


def reconstruct_path(previous_nodes: Dict[str, Optional[str]], start: str, target: str) -> List[str]:
    """Reconstruct the shortest path from start to target using the previous node map."""
    path: List[str] = []
    current = target
    while current is not None:
        path.append(current)
        current = previous_nodes[current]
    path.reverse()

    if path and path[0] == start:
        return path
    return []


def load_graph_from_json(file_path: str) -> Graph:
    """Load a graph from a JSON file with adjacency lists and edge weights."""
    with open(file_path, 'r', encoding='utf-8') as graph_file:
        data = json.load(graph_file)

    graph: Graph = {}
    for node, edges in data.items():
        graph[node] = {str(neighbor): float(weight) for neighbor, weight in edges.items()}

    return graph


def create_sample_graph() -> Graph:
    """Return a sample weighted graph for demonstration and testing."""
    return {
        "A": {"B": 5, "C": 2},
        "B": {"C": 1, "D": 3},
        "C": {"B": 2, "D": 7, "E": 4},
        "D": {"E": 1, "F": 5},
        "E": {"F": 3},
        "F": {}
    }


def print_shortest_paths(distances: Dict[str, float], previous_nodes: Dict[str, Optional[str]], start: str) -> None:
    """Print the shortest path and distance from the start node to every reachable node."""
    nodes = sorted(distances.keys())
    for node in nodes:
        if distances[node] == float('inf'):
            print(f"{start} -> {node}: unreachable")
        else:
            path = reconstruct_path(previous_nodes, start, node)
            path_str = " -> ".join(path)
            print(f"{start} -> {node}: distance = {distances[node]}, path = {path_str}")


def main() -> None:
    parser = argparse.ArgumentParser(description='Dijkstra shortest path demonstration.')
    parser.add_argument('--start', default='A', help='Start node for the shortest path search.')
    parser.add_argument('--graph-file', help='Path to a JSON file containing the graph data.')
    args = parser.parse_args()

    if args.graph_file:
        graph = load_graph_from_json(args.graph_file)
    else:
        graph = create_sample_graph()

    if args.start not in graph:
        raise ValueError(f"Start node '{args.start}' does not exist in the graph.")

    distances, previous_nodes = dijkstra(graph, args.start)
    print_shortest_paths(distances, previous_nodes, args.start)


if __name__ == '__main__':
    main()
