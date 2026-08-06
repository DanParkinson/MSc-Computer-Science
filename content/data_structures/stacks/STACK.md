# Stack

## Definition

A stack is a linear data structure that follows the **Last In, First Out (LIFO)** principle. The last element added is the first element removed.

## Implementations

- Array-backed stack
- Linked-list-backed stack

## Operations

| Operation       | Description                                     | Time Complexity    |
|-----------------|-------------------------------------------------|--------------------|
| `push(element)` | Add an element to the top of the stack          | **O(1)** amortized |
| `pop()`         | Remove and return the top element               | **O(1)**           |
| `peek()`        | Return the top element without removing it      | **O(1)**           |
| `is_empty()`    | Check whether the stack contains any elements   | **O(1)**           |
| `size()`        | Return the number of elements in the stack      | **O(1)**           |
| Search          | Linear search (not a standard stack operation)  | **O(n)**           |

> **Amortized O(1):** Most `push()` operations are O(1). Occasionally the underlying array must be resized, making a single `push()` O(n). Over many pushes, the average cost per operation remains O(1).

## Characteristics

- Last In, First Out (LIFO)
- Elements can only be added, removed, or viewed from the top
- No random access to elements

## Common Use Cases

- Function call stack
- Undo / Redo functionality
- Browser history
- Depth-First Search (DFS)
- Backtracking algorithms
- Expression evaluation and bracket matching