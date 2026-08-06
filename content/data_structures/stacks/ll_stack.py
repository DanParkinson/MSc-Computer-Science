from __future__ import annotations

from typing import Any


class StackNode:
    """
    A node used in a linked-list-backed stack.

    Each node stores:
        - '_data': the value held by the node.
        - '_next': a reference to the next node in the stack.
    """

    def __init__(self, data: Any = None, next_node: StackNode | None = None ) -> None:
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
    def next(self) -> StackNode | None:
        """Return the next node."""
        return self._next

    @next.setter
    def next(self, node: StackNode | None) -> None:
        """Set the next node."""
        if node is not None and not isinstance(node, StackNode):
            raise TypeError("StackNode or None expected")

        self._next = node


class LinkedStack:
    """
    A linked-list-backed stack that follows Last In, First Out (LIFO).

    Logic:
        - '_top' references the top node in the stack.
        - '_size' stores the current number of elements.
        - Each node references the node below it.
        - Unlike an array-backed stack, the stack grows dynamically
          and does not require resizing.

    Methods:
        Push:
            Add a new node to the top of the stack.

        Pop:
            Remove and return the top node's value.

        Peek:
            Return the top node's value without removing it.

        Traverse:
            Visit every node from top to bottom.

        Is Empty:
            Return True when the stack contains no nodes.

        Size:
            Return the number of elements in the stack.
    """

    def __init__(self) -> None:
        self._top: StackNode | None = None
        self._size: int = 0

    def is_empty(self) -> bool:
        """
        Return True if the stack contains no elements.

        Time Complexity: O(1)
        """
        return self._size == 0

    def push(self, value: Any) -> None:
        """
        Add an element to the top of the stack.

        Time Complexity: O(1)
        """
        new_node = StackNode(value, self._top)
        self._top = new_node
        self._size += 1

    def pop(self) -> Any:
        """
        Remove and return the top element.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The stack is empty")

        assert self._top is not None

        removed_node = self._top
        self._top = removed_node.next
        removed_node.next = None

        self._size -= 1

        return removed_node.data

    def peek(self) -> Any:
        """
        Return the top element without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The stack is empty")

        assert self._top is not None
        return self._top.data

    def traverse(self) -> list[Any]:
        """
        Return all values from top to bottom.

        Time Complexity: O(n)
        """
        values: list[Any] = []

        current = self._top

        while current is not None:
            values.append(current.data)
            current = current.next

        return values

    def size(self) -> int:
        """
        Return the number of elements in the stack.

        Time Complexity: O(1)
        """
        return self._size