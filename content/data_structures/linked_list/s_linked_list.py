from typing import Any

class LinkedNode:
    """
    A node used in a singly linked list.

    Each node stores:
        - 'data': the value held by the node.
        - 'next': a reference to the next LinkedNode, or None
          if this is the final node in the list.
    """
    def __init__(self, data: Any = None, next_node: LinkedNode | None = None) -> None:
        self._data = data
        self.next = next_node

    @property
    def data(self) -> Any:
        """Return the value stored in the node."""
        return self._data

    @data.setter
    def data(self, value: Any) -> None:
        """Update the value stored in the node"""
        self._data = value

    @property
    def next(self) -> LinkedNode | None:
        """Return the next node in the linked list"""
        return self._next

    @next.setter
    def next(self, node: LinkedNode | None) -> None:
        """Set the next ndoe int he linked list"""
        if node is not None and not isinstance(node, LinkedNode):
            raise TypeError("LinkedNode object or None expected")

        self._next = node

class LinkedList:
    """
    A singly linked list.

    Logic:
        - '_head' references the first node.
        - '_tail' references the final node.
        - '_size' stores the number of nodes.
        - Each node references only the next node.

    Methods:
        Append:
            Add a new node to the end of the list.

        Prepend:
            Add a new node to the beginning of the list.

        Pop Front:
            Remove and return the first node's value.

        Peek Front:
            Return the first node's value without removing it.

        Is Empty:
            Return True when the list contains no nodes.

        Size:
            Return the number of nodes in the list.
        
        Traverse:
            Return a list of all elements
    """

    def __init__(self) -> None:
        self._head: LinkedNode | None = None
        self._tail: LinkedNode | None = None
        self._size: int = 0

    def is_empty(self) -> bool:
        """Return True if the linked list contains no nodes."""
        return self._size == 0

    def append(self, value: Any) -> None:
        """
        Add a new node to the end of the linked list.

        Time Complexity: O(1)
        """
        new_node = LinkedNode(value)

        if self.is_empty():
            self._head = new_node
            self._tail = new_node
        else:
            # The type checker does not automatically know that the
            # tail cannot be None when the list is not empty.
            assert self._tail is not None

            self._tail.next = new_node
            self._tail = new_node

        self._size += 1

    def prepend(self, value: Any) -> None:
        """
        Add a new node to the beginning of the linked list.

        Time Complexity: O(1)
        """
        new_node = LinkedNode(value, self._head)
        self._head = new_node

        if self._tail is None:
            self._tail = new_node

        self._size += 1

    def pop_front(self) -> Any:
        """
        Remove and return the first value in the linked list.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The linked list is empty")

        assert self._head is not None

        removed_node = self._head
        self._head = removed_node.next
        removed_node.next = None
        self._size -= 1

        if self.is_empty():
            self._tail = None

        return removed_node.data

    def peek_front(self) -> Any:
        """
        Return the first value without removing it.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The linked list is empty")

        assert self._head is not None
        return self._head.data

    def size(self) -> int:
        """
        Return the number of nodes in the linked list.

        Time Complexity: O(1)
        """
        return self._size

    def traverse(self) -> list[Any]:
        """
        Return all values in the linked list.

        Time Complexity: O(n)
        """
        values = []

        current = self._head

        while current is not None:
            values.append(current.data)
            current = current.next

        return values
