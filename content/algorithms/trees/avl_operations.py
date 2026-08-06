from __future__ import annotations

from typing import Any

from data_structures.trees.binary_tree import BinaryTree
from data_structures.trees.avl_tree import AVLNode

class AVLTree(BinaryTree):
    """
    A self balancing Biinary search tree.
    """

    def height(node: AVLNode | None) -> int:
        """
        Return the height of a node.

        An empty subtree has the heoght of 0.

        Time Complexity: O(1)
        """
        if node is None:
            return 0

        return node.height

    def update_height(self, node: AVLNode) -> None:
        """
        Recalculate and update a node's height.

        Logic:
            Node height = 1 + max height of its left and right subtrees.

        Requirements:
            - The childrens stored heights must be correct
        
        Time Complexity: O(1)
        """
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def balance_factor(self, node: AVLNode) -> int:
        """
        Decides wether a rebalance is needed based on the childrens heights

        Logic:
            Balance Factor = 
                left child height - right child height
        
        Interpretation:
            -  0 : Perfectly balanced
            - +1 : Left subtree is one level taller
            - -1 : Right subtree is one level taller
            - > 1 : Left-heavy (requires rebalancing)
            - < -1 : Right-heavy (requires rebalancing)

        Returns:
            The balanace factor of the tree

        Time Complexity: O(1)
        """
        return self.height(node.left) - self.height(node.right)

    def rotate_left(self, node: AVLNode) -> AVLNode:
        """
        Perform a left rotation around the given node.

        A left rotation is used when a node becomes right-heavy
        (Balanace Factor < -1)

        Before:
                10 <-- passed in node
                  \
                  20
                 /  \
              15     30
        
        After:
                20      <- original right
               /  \
             10    30   <- 10 is the orginal node
               \
               15       <- original right childs, right child
        
        Logic:
            1. The right child becomes the new root
            2. The origional root becomes the new roots left child
            3. the new roots left subtree becomes the original roots right subtree
            4. Update the heights of both affected nodes
            5. return the new root of the subtree
        
        Requirements:
            - 'node.right' must exist
        
        Returns:
            The new rott of the rotated subtree

        Time Complexity: O(1)
        """
        new_root = node.right # 20

        if not isinstance(new_root, AVLNode):
            raise TypeError("A left rotation requires a right child.")

        moved_subtree = new_root.left # 15

        new_root.left = node # 10
        node.right = moved_subtree # 15

        self.update_height(node)
        self.update_height(new_root)

        return new_root

    def rotate_right(self, node: AVLNode) -> AVLNode:
        """
        Perform a right rotation around a node.

        A right rotation is used when a node becomes left-heavy
        (Balance Factor > +1).

        Before:
                  30
                 /
                20
              /  \
            10    25

        After:

                20
               /  \
             10    30
                  /
                25

        Logic:
            1. The left child becomes the new root.
            2. The original root becomes the new root's right child.
            3. The new root's right subtree becomes the original root's
            left subtree.
            4. Update the heights of both affected nodes.
            5. Return the new root of the subtree.

        Requirements:
            - 'node.left' must exist.

        Returns:
            The new root of the rotated subtree.

        Time Complexity:
            O(1)
        """
        new_root = node.left # 20

        if not isinstance(new_root, AVLNode):
            raise TypeError("Right rotation requires left child.")

        moved_subtree = new_root.right
        new_root.right = node
        node.left = moved_subtree

        self.update_height(node)
        self.update_height(new_root)

        return new_root

    def rebalance(self, node: AVLNode) -> AVLNode:
        """
        Rebalance an AVL tree subtree if its root is unbalanced.

        Logic:
            - Update the nodes height.
            - Calculate the balance factor.
            - Apply the appropriate rotation:
                - Left-Left
                - Left-Right
                - Right-Right
                - Right-Left

        Returns:
            The root of the balanced subtree.
        
        Time Complexity: O(1)
        """

        self.update_height(node)
        balance = self.balance_factor(node)

        # Left-heavy
        if balance > 1:
            """
            Possible shapes:

                    30            30
                   /             /
                 20      or    10
                /                \
              10                  20

            In both cases, node 30 has a balance factor of +2.

            We now need to inspect the left child to determine whether this is:
                - Left-Left
                - Left-Right
            """

            if self.balance_factor(node.left) >= 0:
                """
                Left-Left case:

                     30
                    /
                   20
                  /
                10

                The left child, 20, has a balance factor of +1.

                This means the left child is also left-heavy, so one right
                rotation around node 30 will rebalance the subtree.
                """
                return self.rotate_right(node)

            """
            Left-Right case:

                    30
                   /
                 10
                   \
                    20

            The left child, 10, has a balance factor of -1.

            This means the parent is left-heavy, but its left child is
            right-heavy.

            First rotate the left child to the left:

                 30
                /
               20
              /
            10

            This converts the subtree into a Left-Left case.

            Then rotate the original node to the right.
            """
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)


        # Right-heavy
        if balance < -1:
            """
            The current node's right subtree is too tall.

            Possible shapes:

                10                 10
                  \                 \
                   20       or      30
                    \               /
                     30           20

            In both cases, node 10 has a balance factor of -2.

            We now inspect the right child to determine whether this is:
                - Right-Right
                - Right-Left
            """

            if self.balance_factor(node.right) <= 0:
                """
                Right-Right case:

                10
                 \
                  20
                    \
                    30

                The right child, 20, has a balance factor of -1.

                This means the right child is also right-heavy, so one left
                rotation around node 10 will rebalance the subtree.
                """
                return self.rotate_left(node)

            """
            Right-Left case:

                10
                 \
                  30
                 /
                20

            The right child, 30, has a balance factor of +1.

            This means the parent is right-heavy, but its right child is
            left-heavy.

            First rotate the right child to the right:

                10
                 \
                  20
                    \
                    30

            This converts the subtree into a Right-Right case.

            Then rotate the original node to the left.
            """
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def insert(self):
        """Still to do"""
        pass

    def delete(self):
        """No idea how to do this as of yet"""
        pass