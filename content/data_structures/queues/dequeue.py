from __future__ import annotations

from typing import Any


class DequeNode:
    """
    A node used in a deque.

    Each node stores:
        - '_data': the value held by the node.
        - '_previous': a reference to the previous node.
        - '_next': a reference to the next node.
    """

    def __init__(self, data: Any = None, previous: DequeNode | None = None, next_node: DequeNode | None = None ) -> None:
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
    def previous(self) -> DequeNode | None:
        return self._previous

    @previous.setter
    def previous(self, node: DequeNode | None) -> None:
        if node is not None and not isinstance(node, DequeNode):
            raise TypeError("DequeNode or None expected")

        self._previous = node

    @property
    def next(self) -> DequeNode | None:
        return self._next

    @next.setter
    def next(self, node: DequeNode | None) -> None:
        if node is not None and not isinstance(node, DequeNode):
            raise TypeError("DequeNode or None expected")

        self._next = node


class Deque:
    """
    A double-ended queue (deque).

    Logic:
        - '_head' references the front of the deque.
        - '_tail' references the rear of the deque.
        - '_size' stores the current number of elements.
        - Nodes are doubly linked, allowing O(1) insertion and
          removal from both ends.

    Methods:
        Append Left:
            Add an element to the front.

        Append Right:
            Add an element to the rear.

        Pop Left:
            Remove and return the front element.

        Pop Right:
            Remove and return the rear element.

        Peek Left:
            Return the front element without removing it.

        Peek Right:
            Return the rear element without removing it.

        Traverse Forward:
            Visit every node from front to rear.

        Traverse Backward:
            Visit every node from rear to front.

        Is Empty:
            Return True when the deque contains no elements.

        Size:
            Return the number of elements.
    """

    def __init__(self) -> None:
        self._head: DequeNode | None = None
        self._tail: DequeNode | None = None
        self._size: int = 0

    def is_empty(self) -> bool:
        """
        Return True if the deque is empty.

        Time Complexity: O(1)
        """
        return self._size == 0

    def append_left(self, value: Any) -> None:
        """
        Add an element to the front.

        Time Complexity: O(1)
        """
        new_node = DequeNode(value)

        if self.is_empty():
            self._head = self._tail = new_node
        else:
            assert self._head is not None

            new_node.next = self._head
            self._head.previous = new_node
            self._head = new_node

        self._size += 1

    def append_right(self, value: Any) -> None:
        """
        Add an element to the rear.

        Time Complexity: O(1)
        """
        new_node = DequeNode(value)

        if self.is_empty():
            self._head = self._tail = new_node
        else:
            assert self._tail is not None

            new_node.previous = self._tail
            self._tail.next = new_node
            self._tail = new_node

        self._size += 1

    def pop_left(self) -> Any:
        """
        Remove and return the front element.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The deque is empty")

        assert self._head is not None

        removed_node = self._head
        self._head = removed_node.next

        if self._head is None:
            self._tail = None
        else:
            self._head.previous = None

        removed_node.next = None

        self._size -= 1

        return removed_node.data

    def pop_right(self) -> Any:
        """
        Remove and return the rear element.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The deque is empty")

        assert self._tail is not None

        removed_node = self._tail
        self._tail = removed_node.previous

        if self._tail is None:
            self._head = None
        else:
            self._tail.next = None

        removed_node.previous = None

        self._size -= 1

        return removed_node.data

    def peek_left(self) -> Any:
        """
        Return the front element without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The deque is empty")

        assert self._head is not None
        return self._head.data

    def peek_right(self) -> Any:
        """
        Return the rear element without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The deque is empty")

        assert self._tail is not None
        return self._tail.data

    def traverse_forward(self) -> list[Any]:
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

    def traverse_backward(self) -> list[Any]:
        """
        Return all values from rear to front.

        Time Complexity: O(n)
        """
        values: list[Any] = []

        current = self._tail

        while current is not None:
            values.append(current.data)
            current = current.previous

        return values

    def size(self) -> int:
        """
        Return the number of elements.

        Time Complexity: O(1)
        """
        return self._size