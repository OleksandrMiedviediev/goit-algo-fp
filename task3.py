from __future__ import annotations

import heapq
from typing import Dict, Hashable, List, Tuple

Graph = Dict[Hashable, List[Tuple[Hashable, float]]]


def dijkstra(graph: Graph, start: Hashable) -> Tuple[dict[Hashable, float], dict[Hashable, Hashable | None]]:
	if start not in graph:
		raise ValueError(f"Початкова вершина '{start}' відсутня в графі.")

	distances: dict[Hashable, float] = {vertex: float("inf") for vertex in graph}
	previous: dict[Hashable, Hashable | None] = {vertex: None for vertex in graph}
	distances[start] = 0.0

	priority_queue: list[tuple[float, Hashable]] = [(0.0, start)]

	while priority_queue:
		current_distance, current_vertex = heapq.heappop(priority_queue)

		if current_distance > distances[current_vertex]:
			continue

		for neighbor, weight in graph[current_vertex]:
			if weight < 0:
				raise ValueError("Алгоритм Дейкстри не підтримує від'ємні ваги ребер.")

			new_distance = current_distance + weight
			if new_distance < distances[neighbor]:
				distances[neighbor] = new_distance
				previous[neighbor] = current_vertex
				heapq.heappush(priority_queue, (new_distance, neighbor))

	return distances, previous


def restore_path(previous: dict[Hashable, Hashable | None], target: Hashable) -> list[Hashable]:
	path: list[Hashable] = []
	current: Hashable | None = target

	while current is not None:
		path.append(current)
		current = previous[current]

	path.reverse()
	return path


def main() -> None:
	graph: Graph = {
		"A": [("B", 4), ("C", 2)],
		"B": [("A", 4), ("C", 1), ("D", 5)],
		"C": [("A", 2), ("B", 1), ("D", 8), ("E", 10)],
		"D": [("B", 5), ("C", 8), ("E", 2), ("F", 6)],
		"E": [("C", 10), ("D", 2), ("F", 3)],
		"F": [("D", 6), ("E", 3)],
	}

	start_vertex = "A"
	distances, previous = dijkstra(graph, start_vertex)

	print(f"Найкоротші відстані від вершини {start_vertex}:")
	for vertex, distance in distances.items():
		if distance == float("inf"):
			print(f"- {vertex}: недосяжна")
		else:
			path = restore_path(previous, vertex)
			path_str = " -> ".join(str(v) for v in path)
			print(f"- {vertex}: {distance} (шлях: {path_str})")


if __name__ == "__main__":
	main()
