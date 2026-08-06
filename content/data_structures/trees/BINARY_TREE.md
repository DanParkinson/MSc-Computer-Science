# Binary Tree

## Definition

A binary tree is a non-linear hierarchical data structure made up of **nodes**. Each node stores a value and has **at most two children**, known as the **left child** and **right child**.

Unlike a Binary Search Tree (BST), a binary tree **does not enforce any ordering** of its values.

## Implementations

- Binary tree
- Binary search tree (BST)
- AVL tree
- Red-Black tree

## Node Structure

Each node contains:

- Data (the value stored in the node)
- A reference to the left child
- A reference to the right child

```text
          Data
        /      \
       /        \
 Left Child   Right Child
```

Example:

```text
        A
       / \
      B   C
     / \
    D   E
```

The values have **no relationship** to one another. This is still a valid binary tree.

## Operations

| Operation | Description | Time Complexity |
|----------|-------------|-----------------|
| `is_empty()` | Check whether the tree contains any nodes | **O(1)** |
| `size()` | Return the number of nodes | **O(1)** |

> A basic binary tree does **not** define how nodes are inserted, deleted or searched. These operations depend on the specific type of binary tree (e.g. Binary Search Tree, AVL Tree, Red-Black Tree).

## Characteristics

- Non-linear data structure
- Hierarchical organisation
- Each node has at most two children
- Nodes are connected using references (pointers)
- No ordering of values
- Dynamic size

## Advantages

- Simple hierarchical structure
- Forms the basis of many specialised tree structures
- Dynamic memory allocation
- Efficient parent-child relationships

## Disadvantages

- No efficient searching
- No ordering of values
- Traversal is required to find elements
- Shape depends entirely on how the tree is constructed

## Binary Tree vs Binary Search Tree

| Binary Tree | Binary Search Tree |
|--------------|--------------------|
| No ordering of values | Left child < Parent < Right child |
| Search is typically O(n) | Average search is O(log n) |
| Insertion has no defined rule | Insertion follows BST ordering |
| General hierarchical structure | Ordered hierarchical structure |