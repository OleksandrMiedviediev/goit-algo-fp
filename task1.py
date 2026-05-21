from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Optional


@dataclass
class Node:
	value: int
	next: Optional["Node"] = None


class SinglyLinkedList:
	def __init__(self, values: Optional[Iterable[int]] = None) -> None:
		self.head: Optional[Node] = None
		if values:
			for value in values:
				self.append(value)

	def append(self, value: int) -> None:
		new_node = Node(value)
		if self.head is None:
			self.head = new_node
			return

		current = self.head
		while current.next is not None:
			current = current.next
		current.next = new_node

	def to_list(self) -> list[int]:
		result: list[int] = []
		current = self.head
		while current is not None:
			result.append(current.value)
			current = current.next
		return result

	def reverse(self) -> None:
		prev: Optional[Node] = None
		current = self.head

		while current is not None:
			next_node = current.next
			current.next = prev
			prev = current
			current = next_node

		self.head = prev

	def sort(self) -> None:
		self.head = self._merge_sort(self.head)

	@staticmethod
	def _merge_sort(head: Optional[Node]) -> Optional[Node]:
		if head is None or head.next is None:
			return head

		left, right = SinglyLinkedList._split(head)
		left_sorted = SinglyLinkedList._merge_sort(left)
		right_sorted = SinglyLinkedList._merge_sort(right)
		return SinglyLinkedList.merge_sorted_nodes(left_sorted, right_sorted)

	@staticmethod
	def _split(head: Node) -> tuple[Node, Optional[Node]]:
		slow = head
		fast = head.next

		while fast is not None and fast.next is not None:
			if slow.next is None:
				break
			slow = slow.next
			fast = fast.next.next

		middle = slow.next
		slow.next = None
		return head, middle

	@staticmethod
	def merge_sorted_nodes(
		first: Optional[Node], second: Optional[Node]
	) -> Optional[Node]:
		dummy = Node(0)
		tail = dummy

		while first is not None and second is not None:
			if first.value <= second.value:
				tail.next = first
				first = first.next
			else:
				tail.next = second
				second = second.next
			tail = tail.next

		tail.next = first if first is not None else second
		return dummy.next


def merge_sorted_lists(
	first_list: SinglyLinkedList, second_list: SinglyLinkedList
) -> SinglyLinkedList:
	merged = SinglyLinkedList()
	merged.head = SinglyLinkedList.merge_sorted_nodes(first_list.head, second_list.head)
	return merged


if __name__ == "__main__":
	linked_list = SinglyLinkedList([7, 3, 9, 1, 5])
	print("Початковий список:", linked_list.to_list())

	linked_list.reverse()
	print("Реверсований список:", linked_list.to_list())

	linked_list.sort()
	print("Відсортований список:", linked_list.to_list())

	first_sorted = SinglyLinkedList([1, 4, 6, 10])
	second_sorted = SinglyLinkedList([2, 3, 7, 8, 11])
	merged_sorted = merge_sorted_lists(first_sorted, second_sorted)
	print("Об'єднаний відсортований список:", merged_sorted.to_list())
