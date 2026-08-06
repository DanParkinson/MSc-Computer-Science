# Linked List Queue

## Definition

A linked-list-backed queue is a queue that follows the **First In, First Out (FIFO)** principle. Instead of storing elements in an array, each element is stored in a node that points to the next node in the queue. The front of the queue is the head of the linked list, and the rear is the tail.

## Implementations

- Linked-list-backed queue
- Array-backed linear queue
- Array-backed circular queue

## Node Structure

Each node contains:

- Data (the value stored in the node)
- A reference to the next node

```text
Front                              Rear
 ↓                                  ↓
+------+------+
| Data | Next |
+------+------+
```

## Operations

| Operation        | Description                                    | Time Complexity |
|------------------|------------------------------------------------|-----------------|
| `enqueue(value)` | Add an element to the rear of the queue        | **O(1)** |
| `dequeue()`      | Remove and return the front element            | **O(1)** |
| `peek()`         | Return the front element without removing it   | **O(1)** |
| `traverse()`     | Visit every node from front to rear            | **O(n)** |
| `is_empty()`     | Check whether the queue contains any elements  | **O(1)** |
| `size()`         | Return the number of elements in the queue     | **O(1)** |

## Characteristics

- First In, First Out (FIFO)
- Dynamic size
- Nodes are not stored contiguously in memory
- The head represents the front of the queue
- The tail represents the rear of the queue
- No array resizing required
- Sequential access only (no direct indexing)

## Advantages

- O(1) enqueue and dequeue operations
- No resizing required
- Memory is allocated as needed
- No wasted capacity
- Can grow until available memory is exhausted

## Disadvantages

- Extra memory required for node references
- No random access (must traverse the queue)
- Less cache-friendly than an array-backed queue
- More memory allocations than an array-backed implementation

## Array-backed vs Linked-list-backed Queue

| Array-backed Queue | Linked-list-backed Queue |
|--------------------|--------------------------|
| Stores elements in an array | Stores elements in linked nodes |
| May require resizing | Never requires resizing |
| Can have unused capacity | Uses only the memory required |
| Better cache locality | More memory allocations |
| `enqueue()` is **O(1)** amortized | `enqueue()` is **O(1)** |
| `dequeue()` is **O(1)** | `dequeue()` is **O(1)** |
