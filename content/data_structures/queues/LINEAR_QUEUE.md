# Queue (Linear Queue)

## Definition

A queue is a linear data structure that follows the **First In, First Out (FIFO)** principle. The first element added is the first element removed.

## Implementations

- Array-backed queue (Linear Queue)
- Circular queue
- Linked-list-backed queue

## Operations

| Operation          | Description                                       | Time Complexity    |
|--------------------|---------------------------------------------------|--------------------|
| `enqueue(element)` | Add an element to the rear of the queue           | **O(1)** amortized |
| `dequeue()`        | Remove and return the front element               | **O(1)**           |
| `peek()`           | Return the front element without removing it      | **O(1)**           |
| `is_empty()`       | Check whether the queue contains any elements     | **O(1)**           |
| `size()`           | Return the number of elements in the queue        | **O(1)**           |
| Search             | Linear search (not a standard queue operation)    | **O(n)**           |

> **Amortized O(1):** Most `enqueue()` operations are O(1). Occasionally the underlying array must be resized, making a single `enqueue()` O(n). Over many enqueues, the average cost per operation remains O(1).

## Characteristics

- First In, First Out (FIFO)
- Elements are added at the rear and removed from the front
- No random access to elements

## Why Linear Queues Are Limited

A linear queue does **not** reuse empty space created by `dequeue()` operations.

For example:

```text
Initial:

[10][20][30][40][50]

After two dequeues:

[ ][ ][30][40][50]
```

Although there are empty spaces at the front of the array, new elements cannot be inserted there because the rear pointer only moves forwards.

Eventually the rear reaches the end of the array, making the queue appear full even though unused space exists.

This limitation is solved by a **Circular Queue**, where the rear wraps around and reuses the empty positions at the beginning of the array.
