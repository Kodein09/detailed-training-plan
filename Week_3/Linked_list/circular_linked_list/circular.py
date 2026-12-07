from __future__ import annotations

from dataclasses import dataclass
from typing import TypeVar, Generic

T = TypeVar('T')

@dataclass(slots=True)
class Node(Generic[T]):
    item: T
    next: Node[T] = None

class CircularLinkedList(Generic[T]):
    def __init__(self):
        self._head: Node[T] | None = None
        self._tail: Node[T] | None = None
        self._length: int = 0

    def insert_at_head(self, item: T) -> None:
        new_node = Node(item)
        self._length += 1
        if not self._head:
            self._head = self._tail = new_node
            return None

        old_head = self._head
        self._head = new_node
        self._head.next = old_head
        return None

    def insert_at(self, index: int, item: T) -> None:
        if not self._head:
            return None

        new_node = Node(item)
        current_node = self._head
        for i in range(index - 1):
            current_node = current_node.next
        next_node = current_node.next
        current_node.next = new_node
        new_node.next = next_node
        self._length += 1
        return None

    def insert_at_tail(self, item: T) -> None:
        new_node = Node(item)
        self._length += 1
        if not self._head:
            self._head = new_node
            self._tail = new_node
            return None

        self._tail.next = new_node
        self._tail = new_node
        return None

    def delete_at_head(self) -> T:
        if not self._head:
            raise IndexError("Delete from empty list")

        old_head = self._head
        self._head = self._head.next
        self._length -= 1
        return old_head.item

    def delete_at(self, index: T) -> T:
        if not self._head:
            raise IndexError("Delete from empty list")

        current_node = self._head
        for i in range(index - 1):
            current_node = current_node.next

        next_node = current_node.next
        old_node = next_node
        current_node.next = next_node
        self._length -= 1
        return old_node.item

    def delete_at_tail(self) -> T:
        if not self._head:
            raise IndexError("Delete from empty list")

        current_node = self._head
        while current_node.next is not self._tail:
            current_node = current_node.next

        old_tail = self._tail
        self._tail = current_node
        current_node.next = self._head
        self._length -= 1
        return old_tail.item

    def traversal_termination(self) -> None:
        pass
