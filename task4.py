from __future__ import annotations

import uuid

import matplotlib.pyplot as plt
import networkx as nx


class Node:
	def __init__(self, key: int, color: str = "skyblue") -> None:
		self.left: Node | None = None
		self.right: Node | None = None
		self.val = key
		self.color = color
		self.id = str(uuid.uuid4())


def add_edges(
	graph: nx.DiGraph,
	node: Node | None,
	pos: dict[str, tuple[float, float]],
	x: float = 0,
	y: float = 0,
	layer: int = 1,
) -> nx.DiGraph:
	if node is not None:
		graph.add_node(node.id, color=node.color, label=node.val)

		if node.left:
			graph.add_edge(node.id, node.left.id)
			left_x = x - 1 / 2**layer
			pos[node.left.id] = (left_x, y - 1)
			add_edges(graph, node.left, pos, x=left_x, y=y - 1, layer=layer + 1)

		if node.right:
			graph.add_edge(node.id, node.right.id)
			right_x = x + 1 / 2**layer
			pos[node.right.id] = (right_x, y - 1)
			add_edges(graph, node.right, pos, x=right_x, y=y - 1, layer=layer + 1)

	return graph


def draw_tree(tree_root: Node, title: str = "Binary Heap") -> None:
	tree = nx.DiGraph()
	pos = {tree_root.id: (0.0, 0.0)}
	add_edges(tree, tree_root, pos)

	colors = [data["color"] for _, data in tree.nodes(data=True)]
	labels = {node_id: data["label"] for node_id, data in tree.nodes(data=True)}

	plt.figure(figsize=(10, 6))
	plt.title(title)
	nx.draw(
		tree,
		pos=pos,
		labels=labels,
		node_size=2500,
		node_color=colors,
	)
	plt.tight_layout()
	plt.show()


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


def visualize_heap(heap: list[int]) -> None:
	root = build_heap_tree(heap)
	if root is None:
		raise ValueError("Купа порожня. Передайте хоча б один елемент.")

	draw_tree(root, title="Візуалізація бінарної купи")


if __name__ == "__main__":
	sample_heap = [1, 3, 6, 5, 9, 8, 12, 11]
	visualize_heap(sample_heap)
