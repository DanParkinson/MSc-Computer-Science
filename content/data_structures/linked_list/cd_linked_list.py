from __future__ import annotations

from typing import Any


class CircularDoublyLinkedNode:
    """
    A node used in a circular doubly linked list.

    Each node stores:
        - '_data': the value held by the node.
        - '_previous': a reference to the previous node.
        - '_next': a reference to the next node.

    Unlike a normal doubly linked list:
        - The head's previous reference points to the tail.
        - The tail's next reference points to the head.
    """

    def __init__(self, data: Any = None, previous: CircularDoublyLinkedNode | None = None, next_node: CircularDoublyLinkedNode | None = None ) -> None:
        self._data = data
        self.previous = previous
        self.next = next_node

    @property
    def data(self) -> Any:
        """Return the value stored in the node."""
        return self._data

    @data.setter
    def data(self, value: Any) -> None:
        """Update the value stored in the node."""
        self._data = value

    @property
    def previous(self) -> CircularDoublyLinkedNode | None:
        """Return the previous node."""
        return self._previous

    @previous.setter
    def previous(self, node: CircularDoublyLinkedNode | None ) -> None:
        """Set the previous node."""
        if node is not None and not isinstance(node, CircularDoublyLinkedNode):
            raise TypeError(
                "CircularDoublyLinkedNode or None expected"
            )

        self._previous = node

    @property
    def next(self) -> CircularDoublyLinkedNode | None:
        """Return the next node."""
        return self._next

    @next.setter
    def next(self, node: CircularDoublyLinkedNode | None ) -> None:
        """Set the next node."""
        if node is not None and not isinstance(node, CircularDoublyLinkedNode):
            raise TypeError(
                "CircularDoublyLinkedNode or None expected"
            )

        self._next = node


class CircularDoublyLinkedList:
    """
    A circular doubly linked list.

    Logic:
        - '_head' references the first node.
        - '_tail' references the final node.
        - '_size' stores the number of nodes.
        - Each node references both the previous and next node.
        - The head's previous reference always points to the tail.
        - The tail's next reference always points to the head.
        - An empty list has both '_head' and '_tail' set to None.

    Methods:
        Append:
            Add a node to the end of the list and maintain both
            circular links.

        Prepend:
            Add a node to the beginning of the list and maintain both
            circular links.

        Pop Front:
            Remove and return the first node's value.

        Pop Back:
            Remove and return the final node's value.

        Peek Front:
            Return the first value without removing it.

        Peek Back:
            Return the final value without removing it.

        Traverse Forward:
            Visit every node from the head to the tail exactly once.

        Traverse Backward:
            Visit every node from the tail to the head exactly once.

        Is Empty:
            Return True when the list contains no nodes.

        Size:
            Return the number of nodes in the list.
    """

    def __init__(self) -> None:
        self._head: CircularDoublyLinkedNode | None = None
        self._tail: CircularDoublyLinkedNode | None = None
        self._size: int = 0

    def is_empty(self) -> bool:
        """
        Return True if the list contains no nodes.

        Time Complexity: O(1)
        """
        return self._size == 0

    def append(self, value: Any) -> None:
        """
        Add a node to the end of the list.

        Time Complexity: O(1)
        """
        new_node = CircularDoublyLinkedNode(value)

        if self.is_empty():
            new_node.previous = new_node
            new_node.next = new_node

            self._head = new_node
            self._tail = new_node
        else:
            assert self._head is not None
            assert self._tail is not None

            new_node.previous = self._tail
            new_node.next = self._head

            self._tail.next = new_node
            self._head.previous = new_node

            self._tail = new_node

        self._size += 1

    def prepend(self, value: Any) -> None:
        """
        Add a node to the beginning of the list.

        Time Complexity: O(1)
        """
        new_node = CircularDoublyLinkedNode(value)

        if self.is_empty():
            new_node.previous = new_node
            new_node.next = new_node

            self._head = new_node
            self._tail = new_node
        else:
            assert self._head is not None
            assert self._tail is not None

            new_node.previous = self._tail
            new_node.next = self._head

            self._head.previous = new_node
            self._tail.next = new_node

            self._head = new_node

        self._size += 1

    def pop_front(self) -> Any:
        """
        Remove and return the first value.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The list is empty")

        assert self._head is not None
        assert self._tail is not None

        removed_node = self._head

        if self._size == 1:
            self._head = None
            self._tail = None
        else:
            new_head = removed_node.next

            assert new_head is not None

            self._head = new_head
            self._head.previous = self._tail
            self._tail.next = self._head

        removed_node.previous = None
        removed_node.next = None

        self._size -= 1

        return removed_node.data

    def pop_back(self) -> Any:
        """
        Remove and return the final value.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The list is empty")

        assert self._head is not None
        assert self._tail is not None

        removed_node = self._tail

        if self._size == 1:
            self._head = None
            self._tail = None
        else:
            new_tail = removed_node.previous

            assert new_tail is not None

            self._tail = new_tail
            self._tail.next = self._head
            self._head.previous = self._tail

        removed_node.previous = None
        removed_node.next = None

        self._size -= 1

        return removed_node.data

    def peek_front(self) -> Any:
        """
        Return the first value without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The list is empty")

        assert self._head is not None
        return self._head.data

    def peek_back(self) -> Any:
        """
        Return the final value without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The list is empty")

        assert self._tail is not None
        return self._tail.data

    def traverse_forward(self) -> list[Any]:
        """
        Return all values from head to tail.

        Time Complexity: O(n)
        """
        values: list[Any] = []

        if self.is_empty():
            return values

        assert self._head is not None

        current = self._head

        while True:
            values.append(current.data)

            current = current.next

            if current is self._head:
                break

            assert current is not None

        return values

    def traverse_backward(self) -> list[Any]:
        """
        Return all values from tail to head.

        Time Complexity: O(n)
        """
        values: list[Any] = []

        if self.is_empty():
            return values

        assert self._tail is not None

        current = self._tail

        while True:
            values.append(current.data)

            current = current.previous

            if current is self._tail:
                break

            assert current is not None

        return values

    def size(self) -> int:
        """
        Return the number of nodes in the list.

        Time Complexity: O(1)
        """
        return self._size