# Tree Terminology

## What is a Tree?

A tree is a **non-linear hierarchical data structure** made up of nodes connected by edges. Each node may have one or more child nodes, forming a parent-child relationship.

Unlike linear data structures (arrays, linked lists, stacks and queues), there is **no single sequential path** through a tree.

Example:

```text
        A
       / \
      B   C
     / \
    D   E
```

## Root

The **root** is the top-most node in the tree.

There is only one root.

```text
        A  ← Root
       / \
      B   C
```

## Parent

A **parent** is a node that has one or more child nodes.

```text
        A
       / \
      B   C

A is the parent of B and C.
```

## Child

A **child** is a node directly below another node.

```text
        A
       / \
      B   C

B and C are children of A.
```

## Siblings

Nodes that share the same parent are called **siblings**.

```text
        A
       / \
      B   C

B and C are siblings.
```

## Leaf Node

A **leaf node** has no children.

```text
        A
       / \
      B   C
     /
    D

Leaf nodes: C and D
```

## Internal Node

An **internal node** is any node that has at least one child.

```text
        A
       / \
      B   C
     /
    D

Internal nodes: A and B
```

## Edge

An **edge** is the connection between two nodes.

```text
        A
       /
      B

The line between A and B is an edge.
```

## Path

A **path** is a sequence of nodes connected by edges.

```text
        A
       / \
      B   C
     /
    D

Path from A to D:

A → B → D
```

## Ancestor

An **ancestor** is any node above another node.

```text
        A
       /
      B
     /
    C

Ancestors of C:
A
B
```

## Descendant

A **descendant** is any node below another node.

```text
        A
       /
      B
     /
    C

Descendants of A:
B
C
```

## Degree

The **degree** of a node is the number of children it has.

```text
        A
       / \
      B   C

Degree(A) = 2
Degree(B) = 0
Degree(C) = 0
```

## Depth

The **depth** of a node is the number of edges from the root to that node.

```text
        A
       / \
      B   C
     /
    D

Depth(A) = 0
Depth(B) = 1
Depth(D) = 2
```

## Height

The **height** of a node is the number of edges on the longest path from that node to a leaf.

```text
        A
       / \
      B   C
     /
    D

Height(D) = 0
Height(B) = 1
Height(A) = 2
```

## Level

The **level** of a node is its position within the tree.

A common convention is:

```text
Level 0
    A

Level 1
    B   C

Level 2
    D
```

Some textbooks begin numbering at **Level 1**, so always check the convention being used.

## Subtree

A **subtree** is any node together with all of its descendants.

```text
        A
       / \
      B   C
     / \
    D   E

The subtree rooted at B is:

      B
     / \
    D   E
```

## Binary Tree

A binary tree is a tree in which every node has **at most two children**.

## Full Binary Tree

Every node has either:

- 0 children, or
- exactly 2 children.

```text
        A
       / \
      B   C
     / \
    D   E
```

## Complete Binary Tree

Every level is completely filled except possibly the last.

The final level is filled **from left to right**.

```text
        A
       / \
      B   C
     / \  /
    D  E F
```

## Perfect Binary Tree

Every internal node has exactly two children **and** all leaves are on the same level.

```text
        A
       / \
      B   C
     / \ / \
    D  E F  G
```

## Balanced Tree

A balanced tree keeps the heights of the left and right subtrees as similar as possible.

Balanced trees have much better search performance than unbalanced trees.

## Degenerate (Skewed) Tree

A degenerate tree has only one child per node.

It behaves much like a linked list.

```text
A
 \
  B
   \
    C
     \
      D
```
