# Priority Queue

## Definition

A priority queue is an **Abstract Data Type (ADT)** in which each element is assigned a priority.

Unlike a normal queue, elements are removed according to their priority rather than the order in which they were inserted.

Priority queues are commonly implemented using a **Binary Heap** because it provides efficient insertion and removal of the highest (or lowest) priority element.

## Priority Queue vs Queue

### Queue (FIFO)

A standard queue follows **First In, First Out (FIFO)**.

Example:

```text
Enqueue:
A
B
C

↓

Front

A
B
C

↓

Dequeue

A
```

The first item inserted is the first item removed.

### Priority Queue

A priority queue removes the item with the highest (or lowest) priority.

Example:

```text
Task            Priority

Email              2
Meeting            5
Fire Alarm        10
```

Removal order:

```text
Fire Alarm

↓

Meeting

↓

Email
```

The highest priority item is always removed first.

## Relationship to Binary Heaps

A priority queue is **not** a binary heap.

Instead, a binary heap is one possible implementation of a priority queue.

```text
Priority Queue (ADT)

↓

Binary Heap (Data Structure)
```

The heap maintains the ordering so that the highest (or lowest) priority element is always located at the root.

## Types of Priority Queue

### Max Priority Queue

Removes the element with the **highest** priority first.

Implemented using a **Max Heap**.

Example:

```text
Priorities

10
8
5
2
```

### Min Priority Queue

Removes the element with the **lowest** priority first.

Implemented using a **Min Heap**.

Example:

```text
Priorities

2
5
8
10
```

## Core Operations

| Operation | Description | Average | Worst |
|-----------|-------------|:-------:|:-----:|
| `enqueue()` | Insert a new item | **O(log n)** | **O(log n)** |
| `dequeue()` | Remove the highest (or lowest) priority item | **O(log n)** | **O(log n)** |
| `peek()` | Return the next item without removing it | **O(1)** | **O(1)** |
| `is_empty()` | Check whether the queue is empty | **O(1)** | **O(1)** |
| `size()` | Return the number of stored items | **O(1)** | **O(1)** |

## Characteristics

- Stores items according to priority.
- Does not preserve insertion order.
- Commonly implemented using a binary heap.
- Fast insertion and removal.
- The root always contains the highest or lowest priority item.

## Advantages

- Efficient scheduling.
- Fast access to the highest priority element.
- Excellent performance when implemented using heaps.
- Widely used in optimisation algorithms.

## Disadvantages

- More complex than a standard queue.
- Does not preserve FIFO ordering.
- Searching for an arbitrary element is inefficient.

## Binary Heap vs Priority Queue

| Binary Heap | Priority Queue |
|--------------|----------------|
| A non-linear data structure | An Abstract Data Type (ADT) |
| Stores values in a complete binary tree | Defines how elements should be removed |
| Maintains the heap property | Maintains priority ordering |
| Usually implemented as an array | Usually implemented using a binary heap |
| Provides the underlying operations | Provides the public interface |
