from __future__ import annotations

from collections import deque
from typing import Any

from data_structures.trees.binary_tree import BinaryTreeNode


def preorder_recursive(root: BinaryTreeNode | None) -> list[Any]:
    """
    Traverse a binary tree recursively in pre-order.

    Order:
        Root -> Left -> Right

    Requirements:
        - The input must be the root of a valid binary tree.
        - Each node may have a left child, a right child, both, or neither.
        - The root may be None if the tree is empty.
        - The tree does not need to be sorted.

    Example:
                A
               / \
              B    C
             / \  / \
            D   E F   G

        Output:
            ["A", "B", "D", "E", "C", "F", "G"]

    Returns:
        A list containing the node values in pre-order.

    Time Complexity:
        O(n), because every node is visited once.

    Space Complexity:
        O(h), where h is the height of the tree.

        - O(log n) for a balanced tree.
        - O(n) for a skewed tree.
    """
    values: list[Any] = []

    def traverse(node: BinaryTreeNode | None) -> None:
        if node is None:
            return

        values.append(node.data)
        traverse(node.left)
        traverse(node.right)

    traverse(root)

    return values


def inorder_recursive(root: BinaryTreeNode | None) -> list[Any]:
    """
    Traverse a binary tree recursively in-order.

    Order:
        Left -> Root -> Right

    Requirements:
        - The input must be the root of a valid binary tree.
        - Each node may have a left child, a right child, both, or neither.
        - The root may be None if the tree is empty.
        - The tree does not need to be sorted.
        - The output is sorted only if the tree satisfies the
          Binary Search Tree ordering property.

    Example:
                A
               / \
              B   C
             / \ / \
            D  E F  G

        Output:
            ["D", "B", "E", "A", "F", "C", "G"]

    Returns:
        A list containing the node values in-order.

    Time Complexity:
        O(n), because every node is visited once.

    Space Complexity:
        O(h), where h is the height of the tree.

        - O(log n) for a balanced tree.
        - O(n) for a skewed tree.
    """
    values: list[Any] = []

    def traverse(node: BinaryTreeNode | None) -> None:
        if node is None:
            return

        traverse(node.left)
        values.append(node.data)
        traverse(node.right)

    traverse(root)

    return values


def postorder_recursive(root: BinaryTreeNode | None) -> list[Any]:
    """
    Traverse a binary tree recursively in post-order.

    Order:
        Left -> Right -> Root

    Requirements:
        - The input must be the root of a valid binary tree.
        - Each node may have a left child, a right child, both, or neither.
        - The root may be None if the tree is empty.
        - The tree does not need to be sorted.

    Example:
                A
               / \
              B   C
             / \ / \
            D  E F  G

        Output:
            ["D", "E", "B", "F", "G", "C", "A"]

    Returns:
        A list containing the node values in post-order.

    Time Complexity:
        O(n), because every node is visited once.

    Space Complexity:
        O(h), where h is the height of the tree.

        - O(log n) for a balanced tree.
        - O(n) for a skewed tree.
    """
    values: list[Any] = []

    def traverse(node: BinaryTreeNode | None) -> None:
        if node is None:
            return

        traverse(node.left)
        traverse(node.right)
        values.append(node.data)

    traverse(root)

    return values


def preorder_iterative(root: BinaryTreeNode | None) -> list[Any]:
    """
    Traverse a binary tree iteratively in pre-order using a stack.

    Order:
        Root -> Left -> Right

    Requirements:
        - The input must be the root of a valid binary tree.
        - Each node may have a left child, a right child, both, or neither.
        - The root may be None if the tree is empty.
        - The tree does not need to be sorted.
        - A stack is required to remember nodes that still need visiting.

    Example:
                A
               / \
              B   C
             / \ / \
            D  E F  G

        Output:
            ["A", "B", "D", "E", "C", "F", "G"]

    Returns:
        A list containing the node values in pre-order.

    Time Complexity:
        O(n), because every node is visited once.

    Space Complexity:
        O(h) for a balanced tree in typical cases.
        O(n) in the worst case.

    Implementation Note:
        The right child is pushed before the left child because a stack
        follows Last In, First Out. This makes the left child get removed
        and processed first.
    """
    if root is None:
        return []

    values: list[Any] = []
    stack: list[BinaryTreeNode] = [root]

    while stack:
        current = stack.pop()
        values.append(current.data)

        if current.right is not None:
            stack.append(current.right)

        if current.left is not None:
            stack.append(current.left)

    return values


def inorder_iterative(root: BinaryTreeNode | None) -> list[Any]:
    """
    Traverse a binary tree iteratively in-order using a stack.

    Order:
        Left -> Root -> Right

    Requirements:
        - The input must be the root of a valid binary tree.
        - Each node may have a left child, a right child, both, or neither.
        - The root may be None if the tree is empty.
        - The tree does not need to be sorted.
        - The output is sorted only if the tree satisfies the
          Binary Search Tree ordering property.
        - A stack is required to remember parent nodes.

    Example:
                A
               / \
              B   C
             / \ / \
            D  E F  G

        Output:
            ["D", "B", "E", "A", "F", "C", "G"]

    Returns:
        A list containing the node values in-order.

    Time Complexity:
        O(n), because every node is visited once.

    Space Complexity:
        O(h), where h is the height of the tree.

        - O(log n) for a balanced tree.
        - O(n) for a skewed tree.

    Implementation Note:
        The algorithm first travels as far left as possible, storing each
        parent on the stack. It then visits the node and moves into its
        right subtree.
    """
    values: list[Any] = []
    stack: list[BinaryTreeNode] = []
    current = root

    while current is not None or stack:
        while current is not None:
            stack.append(current)
            current = current.left

        current = stack.pop()
        values.append(current.data)

        current = current.right

    return values


def postorder_iterative(root: BinaryTreeNode | None) -> list[Any]:
    """
    Traverse a binary tree iteratively in post-order using two stacks.

    Order:
        Left -> Right -> Root

    Requirements:
        - The input must be the root of a valid binary tree.
        - Each node may have a left child, a right child, both, or neither.
        - The root may be None if the tree is empty.
        - The tree does not need to be sorted.
        - Two stacks are used to produce the required traversal order.

    Example:
                A
               / \
              B   C
             / \ / \
            D  E F  G

        Output:
            ["D", "E", "B", "F", "G", "C", "A"]

    Returns:
        A list containing the node values in post-order.

    Time Complexity:
        O(n), because every node is visited once.

    Space Complexity:
        O(n), because the two stacks may collectively store all nodes.

    Implementation Note:
        The first stack creates a Root -> Right -> Left ordering in the
        second stack. Removing nodes from the second stack reverses that
        order into Left -> Right -> Root.
    """
    if root is None:
        return []

    values: list[Any] = []

    first_stack: list[BinaryTreeNode] = [root]
    second_stack: list[BinaryTreeNode] = []

    while first_stack:
        current = first_stack.pop()
        second_stack.append(current)

        if current.left is not None:
            first_stack.append(current.left)

        if current.right is not None:
            first_stack.append(current.right)

    while second_stack:
        values.append(second_stack.pop().data)

    return values


def level_order(root: BinaryTreeNode | None) -> list[Any]:
    """
    Traverse a binary tree level by level using a queue.

    Order:
        Visit all nodes on the current level before moving to the
        next level.

    Requirements:
        - The input must be the root of a valid binary tree.
        - Each node may have a left child, a right child, both, or neither.
        - The root may be None if the tree is empty.
        - The tree does not need to be sorted.
        - A queue is required to process nodes in First In, First Out order.

    Example:
                A
               / \
              B   C
             / \ / \
            D  E F  G

        Output:
            ["A", "B", "C", "D", "E", "F", "G"]

    Returns:
        A list containing the node values in level-order.

    Time Complexity:
        O(n), because every node is visited once.

    Space Complexity:
        O(w), where w is the maximum width of the tree.

        In the worst case, this is O(n).

    Implementation Note:
        Level-order traversal is a form of Breadth-First Search (BFS).
        Nodes are added to the rear of the queue and removed from the front.
    """
    if root is None:
        return []

    values: list[Any] = []
    queue: deque[BinaryTreeNode] = deque([root])

    while queue:
        current = queue.popleft()
        values.append(current.data)

        if current.left is not None:
            queue.append(current.left)

        if current.right is not None:
            queue.append(current.right)

    return values