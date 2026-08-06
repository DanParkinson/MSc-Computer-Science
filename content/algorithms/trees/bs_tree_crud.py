from __future__ import annotations

from typing import Any

from data_structures.trees.binary_tree import BinaryTree, BinaryTreeNode


def insert_iterative(tree: BinaryTree, value: Any) -> bool:
    """
    Insert a value into a Binary Search Tree iteratively.

    Requirements:
        - The tree must be intended for use as a Binary Search Tree.
        - Existing nodes must satisfy the BST ordering property:
            left values < parent value < right values
        - Values must support comparison with < and >.
        - Duplicate values are not permitted.

    Example:
        Starting tree:

                50
               /  \
             25    75

        Insert:
            60

        Result:

                50
               /  \
             25    75
                  /
                 60

    Returns:
        True if the value was inserted.
        False if the value already exists.

    Time Complexity:
        Average: O(log n)
        Worst: O(n), when the tree is skewed.

    Space Complexity:
        O(1)
    """
    new_node = BinaryTreeNode(value)

    if tree.root is None:
        tree._set_root(new_node)
        tree._increase_size()
        return True

    current = tree.root

    while current is not None:
        if value < current.data:
            if current.left is None:
                current.left = new_node
                tree._increase_size()
                return True

            current = current.left

        elif value > current.data:
            if current.right is None:
                current.right = new_node
                tree._increase_size()
                return True

            current = current.right

        else:
            return False

    return False


def insert_recursive(tree: BinaryTree, value: Any) -> bool:
    """
    Insert a value into a Binary Search Tree recursively.

    Requirements:
        - The tree must be intended for use as a Binary Search Tree.
        - Existing nodes must satisfy the BST ordering property.
        - Values must support comparison with < and >.
        - Duplicate values are not permitted.

    Example:
        Starting tree:

                50
               /  \
             25    75

        Insert:
            10

        Result:

                50
               /  \
             25    75
            /
           10

    Returns:
        True if the value was inserted.
        False if the value already exists.

    Time Complexity:
        Average: O(log n)
        Worst: O(n), when the tree is skewed.

    Space Complexity:
        O(h), where h is the height of the tree.
    """
    inserted = False

    def insert_node(node: BinaryTreeNode | None ) -> BinaryTreeNode:
        nonlocal inserted

        if node is None:
            inserted = True
            return BinaryTreeNode(value)

        if value < node.data:
            node.left = insert_node(node.left)
        elif value > node.data:
            node.right = insert_node(node.right)

        return node

    tree._set_root(insert_node(tree.root))

    if inserted:
        tree._increase_size()

    return inserted


def search_iterative(root: BinaryTreeNode | None, target: Any ) -> BinaryTreeNode | None:
    """
    Search for a value in a Binary Search Tree iteratively.

    Requirements:
        - The tree must satisfy the BST ordering property.
        - Values must support comparison with < and >.
        - The root may be None if the tree is empty.

    Example:
                50
               /  \
             25    75
                  /
                 60

        Search:
            60

        Returns:
            The node containing 60.

    Returns:
        The matching node, or None if the value is not found.

    Time Complexity:
        Average: O(log n)
        Worst: O(n)

    Space Complexity:
        O(1)
    """
    current = root

    while current is not None:
        if target == current.data:
            return current

        if target < current.data:
            current = current.left
        else:
            current = current.right

    return None


def search_recursive(root: BinaryTreeNode | None, target: Any ) -> BinaryTreeNode | None:
    """
    Search for a value in a Binary Search Tree recursively.

    Requirements:
        - The tree must satisfy the BST ordering property.
        - Values must support comparison with < and >.
        - The root may be None if the tree is empty.

    Example:
                50
               /  \
             25    75
            /
           10

        Search:
            25

        Returns:
            The node containing 25.

    Returns:
        The matching node, or None if the value is not found.

    Time Complexity:
        Average: O(log n)
        Worst: O(n)

    Space Complexity:
        O(h), where h is the height of the tree.
    """
    if root is None or target == root.data:
        return root

    if target < root.data:
        return search_recursive(root.left, target)

    return search_recursive(root.right, target)


def find_min(root: BinaryTreeNode | None ) -> BinaryTreeNode | None:
    """
    Return the node containing the minimum value.

    Requirements:
        - The tree must satisfy the BST ordering property.
        - The root may be None if the tree is empty.

    Logic:
        The minimum value is the left-most node.

    Example:
                50
               /  \
             25    75
            /
           10

        Returns:
            The node containing 10.

    Time Complexity:
        Average: O(log n)
        Worst: O(n)

    Space Complexity:
        O(1)
    """
    if root is None:
        return None

    current = root

    while current.left is not None:
        current = current.left

    return current


def find_max(root: BinaryTreeNode | None ) -> BinaryTreeNode | None:
    """
    Return the node containing the maximum value.

    Requirements:
        - The tree must satisfy the BST ordering property.
        - The root may be None if the tree is empty.

    Logic:
        The maximum value is the right-most node.

    Example:
                50
               /  \
             25    75
                     \
                     90

        Returns:
            The node containing 90.

    Time Complexity:
        Average: O(log n)
        Worst: O(n)

    Space Complexity:
        O(1)
    """
    if root is None:
        return None

    current = root

    while current.right is not None:
        current = current.right

    return current


def delete(tree: BinaryTree, target: Any) -> bool:
    """
    Delete a value from a Binary Search Tree.

    Requirements:
        - The tree must satisfy the BST ordering property.
        - Values must support comparison with < and >.
        - Duplicate values are not permitted.

    Deletion Cases:
        1. Leaf node:
            Remove the node directly.

        2. One child:
            Replace the node with its child.

        3. Two children:
            Replace the node's value with its in-order successor,
            then delete the successor from the right subtree.

    Example:
        Starting tree:

                50
               /  \
             25    75
                  /  \
                 60   90

        Delete:
            75

        Result:

                50
               /  \
             25    90
                  /
                 60

    Returns:
        True if the value was deleted.
        False if the value was not found.

    Time Complexity:
        Average: O(log n)
        Worst: O(n)

    Space Complexity:
        O(h), because this implementation is recursive.
    """
    deleted = False

    def delete_node(node: BinaryTreeNode | None ) -> BinaryTreeNode | None:
        nonlocal deleted

        if node is None:
            return None

        if target < node.data:
            node.left = delete_node(node.left)
            return node

        if target > node.data:
            node.right = delete_node(node.right)
            return node

        deleted = True

        if node.left is None:
            return node.right

        if node.right is None:
            return node.left

        successor = find_min(node.right)
        assert successor is not None

        node.data = successor.data

        # Delete the copied successor without changing `deleted`.
        node.right = _delete_known_value(node.right, successor.data)
        return node

    tree._set_root(delete_node(tree.root))

    if deleted:
        tree._decrease_size()

    return deleted


def _delete_known_value(node: BinaryTreeNode | None, target: Any) -> BinaryTreeNode | None:
    """
    Delete a value known to exist in a BST subtree.

    This internal helper is used when deleting the in-order successor
    during the two-child deletion case. It does not update tree size.
    """
    if node is None:
        return None

    if target < node.data:
        node.left = _delete_known_value(node.left, target)
        return node

    if target > node.data:
        node.right = _delete_known_value(node.right, target)
        return node

    if node.left is None:
        return node.right

    if node.right is None:
        return node.left

    successor = find_min(node.right)
    assert successor is not None

    node.data = successor.data
    node.right = _delete_known_value(node.right, successor.data)

    return node


def find_successor(root: BinaryTreeNode | None, target: Any ) -> BinaryTreeNode | None:
    """
    Find the in-order successor of a value.

    The successor is the smallest value greater than the target.

    Requirements:
        - The tree must satisfy the BST ordering property.
        - The target value must exist in the tree.
        - Values must support comparison with < and >.

    Example:
                50
               /  \
             25    75
                  /
                 60

        Successor of 60:
            75

        Successor of 50:
            60

    Returns:
        The successor node, or None if:
            - the target does not exist, or
            - the target is the maximum value.

    Time Complexity:
        Average: O(log n)
        Worst: O(n)

    Space Complexity:
        O(1)
    """
    current = root
    successor: BinaryTreeNode | None = None
    target_node: BinaryTreeNode | None = None

    while current is not None:
        if target < current.data:
            successor = current
            current = current.left
        elif target > current.data:
            current = current.right
        else:
            target_node = current
            break

    if target_node is None:
        return None

    if target_node.right is not None:
        return find_min(target_node.right)

    return successor


def find_predecessor(root: BinaryTreeNode | None, target: Any ) -> BinaryTreeNode | None:
    """
    Find the in-order predecessor of a value.

    The predecessor is the largest value smaller than the target.

    Requirements:
        - The tree must satisfy the BST ordering property.
        - The target value must exist in the tree.
        - Values must support comparison with < and >.

    Example:
                50
               /  \
             25    75
                  /
                 60

        Predecessor of 60:
            50

        Predecessor of 50:
            25

    Returns:
        The predecessor node, or None if:
            - the target does not exist, or
            - the target is the minimum value.

    Time Complexity:
        Average: O(log n)
        Worst: O(n)

    Space Complexity:
        O(1)
    """
    current = root
    predecessor: BinaryTreeNode | None = None
    target_node: BinaryTreeNode | None = None

    while current is not None:
        if target > current.data:
            predecessor = current
            current = current.right
        elif target < current.data:
            current = current.left
        else:
            target_node = current
            break

    if target_node is None:
        return None

    if target_node.left is not None:
        return find_max(target_node.left)

    return predecessor