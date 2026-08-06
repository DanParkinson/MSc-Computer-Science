# Circular Doubly Linked List

## Definition

A circular doubly linked list is a doubly linked list in which the **last node points back to the first node**, and the **first node points back to the last node**. Each node stores references to both the previous and next node, allowing traversal in either direction.

## Implementations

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

Unlike a normal doubly linked list, the head and tail are connected.

The links maintained are:

```text
head.previous = tail
tail.next = head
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
- The head and tail are connected to form a loop
- Supports traversal in both directions
- Efficient insertion and removal at both ends
- Sequential access only (no direct indexing)

## Advantages

- Bidirectional traversal
- Circular traversal without reaching `None`
- O(1) insertion and removal at both ends
- Efficient appending with a tail pointer
- Ideal for cyclic data structures
- Memory is allocated as needed

## Disadvantages

- More memory required than all other linked list variants
- No random access (must traverse the list)
- More pointer updates when inserting or deleting nodes
- Traversal must stop explicitly to avoid infinite loops

## Comparison

| Doubly Linked List | Circular Doubly Linked List |
|--------------------|-----------------------------|
| Head previous points to `None` | Head previous points to the tail |
| Tail next points to `None` | Tail next points to the head |
| Traversal stops at `None` | Traversal loops indefinitely |
| Can traverse forwards and backwards | Can traverse forwards and backwards continuously |
| Simpler implementation | More pointer updates required |
