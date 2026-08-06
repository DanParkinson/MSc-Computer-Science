# AVL Tree

## Definition

An AVL tree is a **self-balancing Binary Search Tree (BST)**.

Like a Binary Search Tree, it maintains the ordering property:

- Every value in the left subtree is less than the parent node.
- Every value in the right subtree is greater than the parent node.

Unlike a standard BST, an AVL tree automatically keeps itself balanced after every insertion and deletion.

This ensures searching, insertion, and deletion remain efficient.

---

## Binary Search Tree Property

For every node:

```text
Left Subtree < Parent < Right Subtree
```

Example:

```text
        50
       /  \
     25    75
    / \    / \
  10  40 60  90
```

An in-order traversal produces:

```text
10, 25, 40, 50, 60, 75, 90
```

---

## Balance Factor

The balance factor measures whether a node is balanced.

```text
Balance Factor = Height(Left Subtree) − Height(Right Subtree)
```

Possible values:

| Balance Factor | Meaning |
|---------------:|---------|
| -1 | Balanced |
| 0 | Perfectly balanced |
| +1 | Balanced |
| Less than -1 | Right heavy (requires rebalancing) |
| Greater than +1 | Left heavy (requires rebalancing) |

## Height

The height of a node is the number of edges on the longest path from that node to a leaf.

Example:

```text
        40
       /  \
     20    60
    /
   10
```

| Node | Height |
|------|--------|
| 10 | 0 |
| 20 | 1 |
| 60 | 0 |
| 40 | 2 |

## Rotations

When a node becomes unbalanced, the AVL tree performs rotations to restore balance.

There are four possible cases.

### Left-Left (LL)

Occurs when a node becomes left-heavy because a value was inserted into the left subtree of its left child.

Solution:

- Right Rotation

Example:

Before:

```text
      30
     /
    20
   /
 10
```

After:

```text
      20
     /  \
   10    30
```

---

### Right-Right (RR)

Occurs when a node becomes right-heavy because a value was inserted into the right subtree of its right child.

Solution:

- Left Rotation

Before:

```text
10
  \
   20
     \
      30
```

After:

```text
      20
     /  \
   10    30
```

---

### Left-Right (LR)

Occurs when the left child is right-heavy.

Solution:

1. Left Rotation
2. Right Rotation

Before:

```text
      30
     /
    10
      \
       20
```

After:

```text
      20
     /  \
   10    30
```

---

### Right-Left (RL)

Occurs when the right child is left-heavy.

Solution:

1. Right Rotation
2. Left Rotation

Before:

```text
10
  \
   30
   /
 20
```

After:

```text
      20
     /  \
   10    30
```

## Operations

| Operation | Average | Worst Case |
|-----------|:-------:|:----------:|
| Search | **O(log n)** | **O(log n)** |
| Insert | **O(log n)** | **O(log n)** |
| Delete | **O(log n)** | **O(log n)** |
| Find Minimum | **O(log n)** | **O(log n)** |
| Find Maximum | **O(log n)** | **O(log n)** |

Unlike a standard BST, an AVL tree guarantees logarithmic performance by maintaining balance.

## Characteristics

- Self-balancing Binary Search Tree
- Every node stores its height
- Every node has a balance factor
- Balance factor must remain between **-1** and **+1**
- Rotations restore balance after insertions and deletions
- In-order traversal produces sorted values
- No duplicate values (for this implementation)

## Advantages

- Guaranteed **O(log n)** search
- Guaranteed **O(log n)** insertion
- Guaranteed **O(log n)** deletion
- Never degenerates into a linked list
- Excellent for applications with frequent searching

## Disadvantages

- More complex than a standard BST
- Every insertion and deletion may require rotations
- Each node stores additional information (height)
- Slightly slower insertion and deletion than an unbalanced BST due to balancing overhead

## Binary Search Tree vs AVL Tree

| Binary Search Tree | AVL Tree |
|--------------------|----------|
| May become unbalanced | Always balanced |
| Worst-case search is **O(n)** | Worst-case search is **O(log n)** |
| No rotations | Uses rotations |
| Does not store node height | Stores node height |
| Simpler implementation | More complex implementation |

## Common Use Cases

- In-memory databases
- File systems
- Search-intensive applications
- Ordered collections
- Compilers and symbol tables
- Applications requiring consistently fast lookup times
