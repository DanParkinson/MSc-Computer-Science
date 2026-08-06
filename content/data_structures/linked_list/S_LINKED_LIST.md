# Singly Linked List

## Definition

A singly linked list is a linear data structure made up of **nodes**. Each node stores a value and a reference to the **next** node in the sequence. Unlike an array, the nodes are not stored in contiguous memory.

## Implementations

- Singly linked list
- Doubly linked list
- Circular singly linked list
- Circular doubly linked list

## Node Structure

Each node contains:

- Data (the value stored in the node)
- A reference to the next node

```text
+------+------+
| Data | Next | ───►
+------+------+
```

## Operations

| Operation          | Description                                      | Time Complexity |
|--------------------|--------------------------------------------------|-----------------|
| `append(value)`    | Add a node to the end of the list                | **O(1)*** |
| `prepend(value)`   | Add a node to the beginning of the list          | **O(1)** |
| `pop_front()`      | Remove and return the first node                 | **O(1)** |
| `peek_front()`     | Return the first node without removing it        | **O(1)** |
| `traverse()`       | Visit every node in the list                     | **O(n)** |
| `search(value)`    | Find a value in the list                         | **O(n)** |
| `get(index)`       | Return the value at a given index                | **O(n)** |
| `is_empty()`       | Check whether the list contains any nodes        | **O(1)** |
| `size()`           | Return the number of nodes                       | **O(1)** |

> *`append()` is **O(1)** because this implementation stores a reference to the tail node. Without a tail reference, appending requires traversing the entire list and becomes **O(n)**.

## Characteristics

- Dynamic size
- Nodes are not stored contiguously in memory
- Each node stores a reference to the next node only
- Efficient insertion and removal at the front
- Efficient insertion at the end (with a tail pointer)
- Sequential access only (no direct indexing)

## Advantages

- Dynamic size
- Efficient insertion and deletion at the front
- Efficient appending when a tail pointer is maintained
- No array resizing required
- Memory is allocated as needed

## Disadvantages

- No random access (must traverse the list)
- Extra memory required for node references
- Searching is linear
- Traversing backwards is not possible
