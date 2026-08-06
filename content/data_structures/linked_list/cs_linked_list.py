from __future__ import annotations

from typing import Any


class CircularLinkedNode:
    """
    A node used in a circular singly linked list.

    Each node stores:
        - '_data': the value held by the node.
        - '_next': a reference to the next node.

    Unlike a normal singly linked list, the final node points back
    to the head instead of pointing to None.
    """

    def __init__(self, data: Any = None, next_node: CircularLinkedNode | None = None ) -> None:
        self._data = data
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
    def next(self) -> CircularLinkedNode | None:
        """Return the next node."""
        return self._next

    @next.setter
    def next(self, node: CircularLinkedNode | None) -> None:
        """Set the next node."""
        if node is not None and not isinstance(node, CircularLinkedNode):
            raise TypeError("CircularLinkedNode or None expected")

        self._next = node


class CircularSinglyLinkedList:
    """
    A circular singly linked list.

    Logic:
        - '_head' references the first node.
        - '_tail' references the final node.
        - '_size' stores the number of nodes.
        - Each node references the next node.
        - The tail node always references the head node.
        - An empty list has both '_head' and '_tail' set to None.

    Methods:
        Append:
            Add a node to the end of the list and update the tail
            so that it points back to the head.

        Prepend:
            Add a node to the beginning of the list and update the
            tail so that it points to the new head.

        Pop Front:
            Remove and return the first node.

        Pop Back:
            Traverse to the node before the tail, remove the tail,
            and reconnect the new tail to the head.

        Peek Front:
            Return the first value without removing it.

        Peek Back:
            Return the final value without removing it.

        Traverse:
            Visit every node in the list exactly once.

        Is Empty:
            Return True when the list contains no nodes.

        Size:
            Return the number of nodes in the list.
    """

    def __init__(self) -> None:
        self._head: CircularLinkedNode | None = None
        self._tail: CircularLinkedNode | None = None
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
        new_node = CircularLinkedNode(value)

        if self.is_empty():
            self._head = new_node
            self._tail = new_node
            new_node.next = new_node
        else:
            assert self._head is not None
            assert self._tail is not None

            new_node.next = self._head
            self._tail.next = new_node
            self._tail = new_node

        self._size += 1

    def prepend(self, value: Any) -> None:
        """
        Add a node to the beginning of the list.

        Time Complexity: O(1)
        """
        new_node = CircularLinkedNode(value)

        if self.is_empty():
            self._head = new_node
            self._tail = new_node
            new_node.next = new_node
        else:
            assert self._head is not None
            assert self._tail is not None

            new_node.next = self._head
            self._head = new_node
            self._tail.next = self._head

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
            self._head = removed_node.next
            self._tail.next = self._head

        removed_node.next = None
        self._size -= 1

        return removed_node.data

    def pop_back(self) -> Any:
        """
        Remove and return the final value.

        Time Complexity: O(n)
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
            current = self._head

            while current.next is not self._tail:
                assert current.next is not None
                current = current.next

            current.next = self._head
            self._tail = current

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

    def size(self) -> int:
        """
        Return the number of nodes in the list.

        Time Complexity: O(1)
        """
        return self._size

    def traverse(self) -> list[Any]:
        """
        Return all values in the linked list.

        Time Complexity: O(n)
        """
        values = []

        if self.is_empty():
            return values

        assert self._head is not None

        current = self._head

        while True:
            values.append(current.data)

            if current is self._tail:
                break

            assert current.next is not None
            current = current.next

        return values