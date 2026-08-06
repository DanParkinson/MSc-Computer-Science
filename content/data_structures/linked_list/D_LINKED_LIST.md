# Doubly Linked List

## Definition

A doubly linked list is a linear data structure made up of **nodes**. Each node stores a value, a reference to the **previous** node, and a reference to the **next** node. Unlike a singly linked list, traversal is possible in both directions.

## Implementations

- Doubly linked list
- Circular doubly linked list

## Node Structure

Each node contains:

- Data (the value stored in the node)
- A reference to the previous node
- A reference to the next node

```text
+----------+------+----------+
| Previous | Data |   Next   |
+----------+------+----------+
```

## Operations

| Operation              | Description                                    | Time Complexity |
|------------------------|------------------------------------------------|-----------------|
| `append(value)`        | Add a node to the end of the list              | **O(1)** |
| `prepend(value)`       | Add a node to the beginning of the list        | **O(1)** |
| `pop_front()`          | Remove and return the first node               | **O(1)** |
| `pop_back()`           | Remove and return the final node               | **O(1)** |
| `peek_front()`         | Return the first node without removing it      | **O(1)** |
| `peek_back()`          | Return the final node without removing it      | **O(1)** |
| `traverse_forward()`   | Visit every node from head to tail             | **O(n)** |
| `traverse_backward()`  | Visit every node from tail to head             | **O(n)** |
| `search(value)`        | Find a value in the list                       | **O(n)** |
| `get(index)`           | Return the value at a given index              | **O(n)** |
| `is_empty()`           | Check whether the list contains any nodes      | **O(1)** |
| `size()`               | Return the number of nodes                     | **O(1)** |

## Characteristics

- Dynamic size
- Nodes are not stored contiguously in memory
- Each node stores references to both the previous and next node
- Supports traversal in both directions
- Efficient insertion and removal at both the head and tail
- Sequential access only (no direct indexing)

## Advantages

- Bidirectional traversal
- O(1) insertion and removal at both ends
- Efficient appending with a tail pointer
- No array resizing required
- Simpler deletion of known nodes than a singly linked list
- Memory is allocated as needed

## Disadvantages

- More memory required than a singly linked list (stores two references per node)
- No random access (must traverse the list)
- More pointer updates are required when inserting or deleting nodes

## Singly vs Doubly Linked List

| Singly Linked List | Doubly Linked List |
|--------------------|--------------------|
| Stores only the next node | Stores both previous and next nodes |
| Can only traverse forwards | Can traverse forwards and backwards |
| Uses less memory | Uses more memory |
| Simpler implementation | More pointer updates required |
| `pop_back()` is O(n) | `pop_back()` is O(1) with a tail pointer |
