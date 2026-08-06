# Circular Queue

## Definition

A circular queue is an improved version of a linear queue that follows the **First In, First Out (FIFO)** principle. Instead of wasting empty space at the front of the array, the front and rear pointers **wrap around** to the beginning of the array when they reach the end.

## Implementations

- Array-backed circular queue

## Operations

| Operation          | Description                                       | Time Complexity    |
|--------------------|---------------------------------------------------|--------------------|
| `enqueue(element)` | Add an element to the rear of the queue           | **O(1)** amortized |
| `dequeue()`        | Remove and return the front element               | **O(1)**           |
| `peek()`           | Return the front element without removing it      | **O(1)**           |
| `is_empty()`       | Check whether the queue contains any elements     | **O(1)**           |
| `is_full()`        | Check whether the queue is full                   | **O(1)**           |
| `size()`           | Return the number of elements in the queue        | **O(1)**           |
| Search             | Linear search (not a standard queue operation)    | **O(n)**           |

> **Amortized O(1):** Most `enqueue()` operations are O(1). Occasionally the underlying array must be resized, making a single `enqueue()` O(n). Over many enqueues, the average cost per operation remains O(1).

## Characteristics

- First In, First Out (FIFO)
- Elements are added at the rear and removed from the front
- The front and rear pointers wrap around when they reach the end of the array
- Reuses empty space created by `dequeue()` operations

## Wrapping Around

Suppose the queue has a capacity of **5**.

After several operations:

```text
Index :   0    1    2    3    4
Queue : [40] [50] [ ] [20] [30]

front = 3
rear  = 2
```

Although `rear` is numerically smaller than `front`, the logical queue is:

```text
20 → 30 → 40 → 50
```

The pointers wrap around using modulo arithmetic:

```python
self._rear = (self._rear + 1) % len(self._queue)
self._front = (self._front + 1) % len(self._queue)
```

For example, if the queue has a capacity of `5`:

```text
rear = 4

(4 + 1) % 5 = 0
```

The next element is inserted at index `0`, allowing the queue to reuse empty space at the beginning of the array.

## Advantages over a Linear Queue

- Reuses empty space instead of wasting it
- Avoids the queue appearing full when free space exists
- Better memory utilisation
- Still provides O(1) enqueue and dequeue operations
