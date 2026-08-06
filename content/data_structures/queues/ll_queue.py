from __future__ import annotations

from typing import Any


class QueueNode:
    """
    A node used in a linked-list-backed queue.

    Each node stores:
        - '_data': the value held by the node.
        - '_next': a reference to the next node.
    """

    def __init__(self, data: Any = None, next_node: QueueNode | None = None ) -> None:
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
    def next(self) -> QueueNode | None:
        """Return the next node."""
        return self._next

    @next.setter
    def next(self, node: QueueNode | None) -> None:
        """Set the next node."""
        if node is not None and not isinstance(node, QueueNode):
            raise TypeError("QueueNode or None expected")

        self._next = node


class LinkedQueue:
    """
    A linked-list-backed queue that follows First In, First Out (FIFO).

    Logic:
        - '_head' references the front of the queue.
        - '_tail' references the rear of the queue.
        - '_size' stores the current number of elements.
        - Each node references the next node.
        - Unlike an array-backed queue, the queue grows dynamically
          and does not require resizing.

    Methods:
        Enqueue:
            Add a new node to the rear of the queue.

        Dequeue:
            Remove and return the front node's value.

        Peek:
            Return the front node's value without removing it.

        Traverse:
            Visit every node from front to rear.

        Is Empty:
            Return True when the queue contains no nodes.

        Size:
            Return the number of elements in the queue.
    """

    def __init__(self) -> None:
        self._head: QueueNode | None = None
        self._tail: QueueNode | None = None
        self._size: int = 0

    def is_empty(self) -> bool:
        """
        Return True if the queue contains no elements.

        Time Complexity: O(1)
        """
        return self._size == 0

    def enqueue(self, value: Any) -> None:
        """
        Add an element to the rear of the queue.

        Time Complexity: O(1)
        """
        new_node = QueueNode(value)

        if self.is_empty():
            self._head = new_node
            self._tail = new_node
        else:
            assert self._tail is not None

            self._tail.next = new_node
            self._tail = new_node

        self._size += 1

    def dequeue(self) -> Any:
        """
        Remove and return the front element.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The queue is empty")

        assert self._head is not None

        removed_node = self._head
        self._head = removed_node.next
        removed_node.next = None

        self._size -= 1

        if self.is_empty():
            self._tail = None

        return removed_node.data

    def peek(self) -> Any:
        """
        Return the front element without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The queue is empty")

        assert self._head is not None
        return self._head.data

    def traverse(self) -> list[Any]:
        """
        Return all values from front to rear.

        Time Complexity: O(n)
        """
        values: list[Any] = []

        current = self._head

        while current is not None:
            values.append(current.data)
            current = current.next

        return values

    def size(self) -> int:
        """
        Return the number of elements in the queue.

        Time Complexity: O(1)
        """
        return self._size