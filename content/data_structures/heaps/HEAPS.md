# Binary Heap

## Definition

A binary heap is a complete binary tree that satisfies the **heap property**.

Unlike a Binary Search Tree, a binary heap is **not sorted**. It only guarantees an ordering between each parent and its children.

Binary heaps are commonly used to implement **priority queues**.

## Properties

A binary heap has two defining properties:

1. **Complete Tree Property**
2. **Heap Property**

Both properties must be true for a valid binary heap.

## Complete Tree Property

A binary heap is always a **complete binary tree**.

This means:

- Every level is completely filled except possibly the last.
- The final level is filled from left to right.
- There can never be gaps between nodes.

Example:

```text
        10
      /    \
    20      30
   /  \
 40   50
```

Valid ✓

Example:

```text
        10
      /    \
    20      30
      \
      50
```

Invalid ✗

The missing left child creates a gap.

## Heap Property

Every parent must satisfy a relationship with its children.

There are two common variations.

### Min Heap

Every parent is less than or equal to its children.

```text
Parent ≤ Left Child

Parent ≤ Right Child
```

Example:

```text
        5
      /   \
     8    12
    / \
   15 20
```

### Max Heap

Every parent is greater than or equal to its children.

```text
Parent ≥ Left Child

Parent ≥ Right Child
```

Example:

```text
        50
      /    \
    30      20
   /  \
 10   15
```

## Binary Heap vs Binary Search Tree

A Binary Search Tree follows:

```text
Left < Parent < Right
```

A Binary Heap does **not**.

Example:

```text
        5
      /   \
    20     8
```

This is a perfectly valid Min Heap.

Although 20 is greater than 8, that does not matter.

The only requirement is that every parent satisfies the heap property.

## Array Representation

Binary heaps are almost always stored in an array rather than using nodes.

Example tree:

```text
        10
      /    \
    20      30
   /  \    /
 40   50  60
```

Stored as:

```text
Index

0   1   2   3   4   5

10 20 30 40 50 60
```

No pointers are required.

## Operations

| Operation | Average | Worst |
|-----------|:-------:|:-----:|
| Insert | O(log n) | O(log n) |
| Remove Root | O(log n) | O(log n) |
| Peek Root | O(1) | O(1) |
| Heapify | O(n) | O(n) |

## Characteristics

- Complete binary tree.
- Usually implemented using an array.
- Supports fast insertion.
- Supports fast removal of the root.
- Not sorted.
- Efficient for priority queues.

## Advantages

- Simple array implementation.
- No pointers required.
- Efficient insertion and deletion.
- Memory efficient.
- Excellent cache performance.

## Disadvantages

- Does not support fast searching.
- Does not maintain sorted order.
- Only the root is guaranteed to be the minimum or maximum value.
