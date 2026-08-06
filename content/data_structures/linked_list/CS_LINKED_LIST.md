# Circular Singly Linked List

## Definition

A circular singly linked list is a singly linked list in which the **last node points back to the first node (head)** instead of pointing to `None`. This forms a continuous loop, allowing traversal to continue indefinitely.

## Implementations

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

The difference from a normal singly linked list is that the final node points back to the head.

```text
Head                          Tail
 ↓                             ↓
[10] → [20] → [30] → [40] ───┐
 ↑                            │
 └────────────────────────────┘
```

## Operations

| Operation       | Description                                    | Time Complexity |
|-----------------|------------------------------------------------|-----------------|
| `append(value)` | Add a node to the end of the list              | **O(1)** |
| `prepend(value)`| Add a node to the beginning of the list        | **O(1)** |
| `pop_front()`   | Remove and return the first node               | **O(1)** |
| `pop_back()`    | Remove and return the final node               | **O(n)** |
| `peek_front()`  | Return the first node without removing it      | **O(1)** |
| `peek_back()`   | Return the final node without removing it      | **O(1)** |
| `search(value)` | Find a value in the list                       | **O(n)** |
| `get(index)`    | Return the value at a given index              | **O(n)** |
| `is_empty()`    | Check whether the list contains any nodes      | **O(1)** |
| `size()`        | Return the number of nodes                     | **O(1)** |

## Characteristics

- Dynamic size
- Nodes are not stored contiguously in memory
- Each node points only to the next node
- The tail node always points back to the head
- Traversal can continue indefinitely unless explicitly stopped
- Sequential access only (no direct indexing)

## Advantages

- Efficient insertion at both the beginning and end (with a tail pointer)
- No wasted `None` reference at the end of the list
- Ideal for repeatedly cycling through elements
- Memory is allocated as needed

## Disadvantages

- No random access
- Searching requires traversal
- Traversal must stop explicitly to avoid infinite loops
- Removing the last node requires traversal to find the previous node

## Singly vs Circular Singly Linked List

| Singly Linked List | Circular Singly Linked List |
|--------------------|-----------------------------|
| Tail points to `None` | Tail points back to the head |
| Traversal ends at `None` | Traversal loops indefinitely |
| Simpler traversal | Must detect when traversal returns to the head |
| Suitable for one-way lists | Suitable for cyclic structures |
