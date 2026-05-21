from __future__ import annotations

from collections import deque
from dataclasses import dataclass
import uuid

import matplotlib.pyplot as plt
import networkx as nx


@dataclass
class Node:
	val: int
	color: str = "#1A2A6C"
	left: Node | None = None
	right: Node | None = None

	def __post_init__(self) -> None:
		self.id = str(uuid.uuid4())


def build_heap_tree(heap: list[int]) -> Node | None:
	if not heap:
		return None

	nodes = [Node(value) for value in heap]
	for index, node in enumerate(nodes):
		left_index = 2 * index + 1
		right_index = 2 * index + 2

		if left_index < len(nodes):
			node.left = nodes[left_index]
		if right_index < len(nodes):
			node.right = nodes[right_index]

	return nodes[0]


def collect_tree_layout(root: Node) -> tuple[nx.DiGraph, dict[str, tuple[float, float]]]:
	graph = nx.DiGraph()
	pos: dict[str, tuple[float, float]] = {root.id: (0.0, 0.0)}

	queue = deque([(root, 0.0, 0.0, 1)])
	while queue:
		node, x, y, layer = queue.popleft()
		graph.add_node(node.id, color=node.color, label=node.val)

		if node.left is not None:
			left_x = x - 1 / 2**layer
			pos[node.left.id] = (left_x, y - 1)
			graph.add_edge(node.id, node.left.id)
			queue.append((node.left, left_x, y - 1, layer + 1))

		if node.right is not None:
			right_x = x + 1 / 2**layer
			pos[node.right.id] = (right_x, y - 1)
			graph.add_edge(node.id, node.right.id)
			queue.append((node.right, right_x, y - 1, layer + 1))

	return graph, pos


def bfs(root: Node) -> list[Node]:
	order: list[Node] = []
	queue = deque([root])

	while queue:
		node = queue.popleft()
		order.append(node)

		if node.left is not None:
			queue.append(node.left)
		if node.right is not None:
			queue.append(node.right)

	return order


def dfs(root: Node) -> list[Node]:
	order: list[Node] = []
	stack = [root]

	while stack:
		node = stack.pop()
		order.append(node)

		if node.right is not None:
			stack.append(node.right)
		if node.left is not None:
			stack.append(node.left)

	return order


def gradient_colors(count: int) -> list[str]:
	if count <= 0:
		return []

	dark = (18, 52, 86)
	light = (194, 232, 255)

	if count == 1:
		return ["#123456"]

	colors: list[str] = []
	for i in range(count):
		ratio = i / (count - 1)
		r = int(dark[0] + (light[0] - dark[0]) * ratio)
		g = int(dark[1] + (light[1] - dark[1]) * ratio)
		b = int(dark[2] + (light[2] - dark[2]) * ratio)
		colors.append(f"#{r:02X}{g:02X}{b:02X}")
	return colors


def assign_traversal_colors(order: list[Node]) -> dict[str, str]:
	colors = gradient_colors(len(order))
	return {node.id: colors[index] for index, node in enumerate(order)}


def draw_traversal(root: Node, order: list[Node], title: str) -> None:
	graph, pos = collect_tree_layout(root)
	color_map = assign_traversal_colors(order)

	node_colors = [color_map[node_id] for node_id in graph.nodes()]
	labels = {node_id: data["label"] for node_id, data in graph.nodes(data=True)}

	plt.figure(figsize=(10, 6))
	plt.title(title)
	nx.draw(
		graph,
		pos=pos,
		labels=labels,
		node_color=node_colors,
		node_size=2500,
	)
	plt.tight_layout()
	plt.show()


def main() -> None:
	heap = [0, 4, 1, 5, 10, 3]
	root = build_heap_tree(heap)
	if root is None:
		raise ValueError("Купа порожня")

	dfs_order = dfs(root)
	bfs_order = bfs(root)

	print("DFS порядок:", [node.val for node in dfs_order])
	print("BFS порядок:", [node.val for node in bfs_order])

	draw_traversal(root, dfs_order, "Обхід у глибину (DFS, стек)")
	draw_traversal(root, bfs_order, "Обхід у ширину (BFS, черга)")


if __name__ == "__main__":
	main()
