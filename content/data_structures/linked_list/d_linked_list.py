from __future__ import annotations

from typing import Any


class DoublyLinkedNode:
    """
    A node used in a doubly linked list.

    Each node stores:
        - '_data': the value held by the node.
        - '_previous': a reference to the previous node.
        - '_next': a reference to the next node.
    """

    def __init__(self, data: Any = None, previous: DoublyLinkedNode | None = None, next_node: DoublyLinkedNode | None = None ) -> None:
        self._data = data
        self.previous = previous
        self.next = next_node

    @property
    def data(self) -> Any:
        return self._data

    @data.setter
    def data(self, value: Any) -> None:
        self._data = value

    @property
    def previous(self) -> DoublyLinkedNode | None:
        return self._previous

    @previous.setter
    def previous(self, node: DoublyLinkedNode | None) -> None:
        if node is not None and not isinstance(node, DoublyLinkedNode):
            raise TypeError("DoublyLinkedNode or None expected")

        self._previous = node

    @property
    def next(self) -> DoublyLinkedNode | None:
        return self._next

    @next.setter
    def next(self, node: DoublyLinkedNode | None) -> None:
        if node is not None and not isinstance(node, DoublyLinkedNode):
            raise TypeError("DoublyLinkedNode or None expected")

        self._next = node


class DoublyLinkedList:
    """
    A doubly linked list.

    Logic:
        - '_head' references the first node.
        - '_tail' references the final node.
        - '_size' stores the number of nodes.
        - Every node stores references to both the previous
        and next node.

    Methods:
        Append:
            Add a new node to the end of the list.

        Prepend:
            Add a new node to the beginning of the list.

        Pop Front:
            Remove and return the first node's value.

        Pop Back:
            Remove and return the final node's value.

        Peek Front:
            Return the first node's value without removing it.

        Peek Back:
            Return the final node's value without removing it.

        Traverse Forward:
            Visit every node from the head to the tail.

        Traverse Backward:
            Visit every node from the tail to the head.

        Is Empty:
            Return True when the list contains no nodes.

        Size:
            Return the number of nodes in the list.
    """

    def __init__(self) -> None:
        self._head: DoublyLinkedNode | None = None
        self._tail: DoublyLinkedNode | None = None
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
        new_node = DoublyLinkedNode(value)

        if self.is_empty():
            self._head = new_node
            self._tail = new_node
        else:
            assert self._tail is not None

            new_node.previous = self._tail
            self._tail.next = new_node
            self._tail = new_node

        self._size += 1

    def prepend(self, value: Any) -> None:
        """
        Add a node to the beginning of the list.

        Time Complexity: O(1)
        """
        new_node = DoublyLinkedNode(value)

        if self.is_empty():
            self._head = new_node
            self._tail = new_node
        else:
            assert self._head is not None

            new_node.next = self._head
            self._head.previous = new_node
            self._head = new_node

        self._size += 1

    def pop_front(self) -> Any:
        """
        Remove and return the first node.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The list is empty")

        assert self._head is not None

        removed_node = self._head
        self._head = removed_node.next

        if self._head is None:
            self._tail = None
        else:
            self._head.previous = None

        removed_node.next = None
        removed_node.previous = None

        self._size -= 1

        return removed_node.data

    def pop_back(self) -> Any:
        """
        Remove and return the final node.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The list is empty")

        assert self._tail is not None

        removed_node = self._tail
        self._tail = removed_node.previous

        if self._tail is None:
            self._head = None
        else:
            self._tail.next = None

        removed_node.previous = None
        removed_node.next = None

        self._size -= 1

        return removed_node.data

    def peek_front(self) -> Any:
        """
        Return the first node without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The list is empty")

        assert self._head is not None
        return self._head.data

    def peek_back(self) -> Any:
        """
        Return the final node without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The list is empty")

        assert self._tail is not None
        return self._tail.data

    def size(self) -> int:
        """
        Return the number of nodes.

        Time Complexity: O(1)
        """
        return self._size

    def traverse_forward(self) -> list[Any]:
        """
        Return all values from head to tail.

        Time Complexity: O(n)
        """
        values = []

        current = self._head

        while current is not None:
            values.append(current.data)
            current = current.next

        return values

    def traverse_backward(self) -> list[Any]:
        """
        Return all values from tail to head.

        Time Complexity: O(n)
        """
        values = []

        current = self._tail

        while current is not None:
            values.append(current.data)
            current = current.previous

        return values