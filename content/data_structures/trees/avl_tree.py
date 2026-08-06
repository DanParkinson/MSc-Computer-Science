from __future__ import annotations

from typing import Any

from data_structures.trees.binary_tree import BinaryTree, BinaryTreeNode

class AVLNode(BinaryTreeNode):
    """
    A node used on an AVL tree.

    An AVL node inherits:
        - data
        - left child
        - right child

    It adds:
        - height - must start at 1 because 0 represents an empty tree
    """

    def __init__(self, data: Any = None, left: AVLNode | None = None, right: AVLNode | None = None) -> None:
        super().__init__(data, left, right)
        self._height: int = 1

    @property
    def height(self) -> int:
        """Return the height stored for this node."""
        return self._height

    @height.setter
    def height(self, value: int) -> None:
        """Update the height stored for this node."""
        if value < 1:
            raise ValueError("Node height must be at least 1.")

        self._height = value



