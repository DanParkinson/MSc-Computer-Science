from __future__ import annotations

from typing import Any


class BinaryTreeNode:
    """
    A node used in a binary tree.

    Each node stores:
        - '_data': the value held by the node.
        - '_left': a reference to the left child.
        - '_right': a reference to the right child.

    This base node can also be inherited by specialised tree nodes.
    """

    def __init__(self, data: Any = None, left: BinaryTreeNode | None = None, right: BinaryTreeNode | None = None ) -> None:
        self._data = data
        self.left = left
        self.right = right

    @property
    def data(self) -> Any:
        """Return the value stored in the node."""
        return self._data

    @data.setter
    def data(self, value: Any) -> None:
        """Update the value stored in the node."""
        self._data = value

    @property
    def left(self) -> BinaryTreeNode | None:
        """Return the left child."""
        return self._left

    @left.setter
    def left(self, node: BinaryTreeNode | None) -> None:
        """Set the left child."""
        if node is not None and not isinstance(node, BinaryTreeNode):
            raise TypeError("BinaryTreeNode or None expected")

        self._left = node

    @property
    def right(self) -> BinaryTreeNode | None:
        """Return the right child."""
        return self._right

    @right.setter
    def right(self, node: BinaryTreeNode | None) -> None:
        """Set the right child."""
        if node is not None and not isinstance(node, BinaryTreeNode):
            raise TypeError("BinaryTreeNode or None expected")

        self._right = node


class BinaryTree:
    """
    A base binary tree.

    Logic:
        - '_root' references the root node.
        - '_size' stores the number of nodes.
        - Every node has at most two children:
            - A left child
            - A right child
        - This class does not enforce any ordering of values.
        - Specialised trees can inherit from this class and add their
          own rules for insertion, searching, deletion and balancing.

    Methods:
        Root:
            Return the root node.

        Is Empty:
            Return True when the tree contains no nodes.

        Size:
            Return the number of nodes in the tree.

        _Set Root:
            Internally replace the root node.

        _Increase Size:
            Internally increase the node count.

        _Decrease Size:
            Internally decrease the node count.
    """

    def __init__(self) -> None:
        self._root: BinaryTreeNode | None = None
        self._size: int = 0

    @property
    def root(self) -> BinaryTreeNode | None:
        """
        Return the root node.

        Time Complexity: O(1)
        """
        return self._root

    def is_empty(self) -> bool:
        """
        Return True if the tree contains no nodes.

        Time Complexity: O(1)
        """
        return self._size == 0

    def size(self) -> int:
        """
        Return the number of nodes in the tree.

        Time Complexity: O(1)
        """
        return self._size

    def _set_root(self, node: BinaryTreeNode | None) -> None:
        """
        Set the root node.

        Intended for use by subclasses and tree algorithms.

        Time Complexity: O(1)
        """
        if node is not None and not isinstance(node, BinaryTreeNode):
            raise TypeError("BinaryTreeNode or None expected")

        self._root = node

    def _increase_size(self) -> None:
        """
        Increase the number of nodes by one.

        Intended for use by insertion algorithms.

        Time Complexity: O(1)
        """
        self._size += 1

    def _decrease_size(self) -> None:
        """
        Decrease the number of nodes by one.

        Intended for use by deletion algorithms.

        Time Complexity: O(1)
        """
        if self._size == 0:
            raise ValueError("Tree size cannot be negative")

        self._size -= 1