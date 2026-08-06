# Deque (Double-Ended Queue)

## Definition

A deque (double-ended queue) is a linear data structure that allows elements to be **added and removed from both the front and the rear**. It combines the behaviour of both a stack and a queue.

## Implementations

- Doubly linked list (most common)
- Circular array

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

| Operation              | Description                                   | Time Complexity |
|------------------------|-----------------------------------------------|-----------------|
| `append_left(value)`   | Add an element to the front                   | **O(1)** |
| `append_right(value)`  | Add an element to the rear                    | **O(1)** |
| `pop_left()`           | Remove and return the front element           | **O(1)** |
| `pop_right()`          | Remove and return the rear element            | **O(1)** |
| `peek_left()`          | Return the front element without removing it  | **O(1)** |
| `peek_right()`         | Return the rear element without removing it   | **O(1)** |
| `traverse_forward()`   | Visit every node from front to rear           | **O(n)** |
| `traverse_backward()`  | Visit every node from rear to front           | **O(n)** |
| `is_empty()`           | Check whether the deque contains any elements | **O(1)** |
| `size()`               | Return the number of elements                 | **O(1)** |

## Characteristics

- Double-ended queue (Deque)
- Dynamic size
- Supports insertion at both ends
- Supports removal at both ends
- Nodes are not stored contiguously in memory
- Sequential access only (no direct indexing)

## Advantages

- O(1) insertion at both ends
- O(1) removal at both ends
- Can be used as either a stack or a queue
- No array resizing required
- Memory is allocated as needed

## Disadvantages

- Extra memory required for node references
- No random access (must traverse the deque)
- More pointer updates than a singly linked list
- Less cache-friendly than an array-backed implementation

## Queue vs Deque

| Queue | Deque |
|--------|-------|
| Insert at rear only | Insert at both ends |
| Remove from front only | Remove from both ends |
| FIFO behaviour | FIFO or LIFO behaviour |
| More restrictive | More flexible |

## Stack vs Queue vs Deque

| Structure | Add | Remove | Behaviour |
|-----------|-----|--------|-----------|
| Stack | Top | Top | LIFO |
| Queue | Rear | Front | FIFO |
| Deque | Front or Rear | Front or Rear | FIFO or LIFO |
