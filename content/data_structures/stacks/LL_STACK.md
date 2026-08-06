# Linked List Stack

## Definition

A linked-list-backed stack is a stack that follows the **Last In, First Out (LIFO)** principle. Instead of storing elements in an array, each element is stored in a node that points to the next node in the stack. The top of the stack is the head of the linked list.

## Implementations

- Linked-list-backed stack
- Array-backed stack

## Node Structure

Each node contains:

- Data (the value stored in the node)
- A reference to the next node

```text
Top
 ↓
+------+------+
| Data | Next |
+------+------+
```

## Operations

| Operation     | Description                                    | Time Complexity |
|---------------|------------------------------------------------|-----------------|
| `push(value)` | Add an element to the top of the stack         | **O(1)** |
| `pop()`       | Remove and return the top element              | **O(1)** |
| `peek()`      | Return the top element without removing it     | **O(1)** |
| `traverse()`  | Visit every node from top to bottom            | **O(n)** |
| `is_empty()`  | Check whether the stack contains any elements  | **O(1)** |
| `size()`      | Return the number of elements in the stack     | **O(1)** |

## Characteristics

- Last In, First Out (LIFO)
- Dynamic size
- Nodes are not stored contiguously in memory
- The top of the stack is the head of the linked list
- No array resizing required
- Sequential access only (no direct indexing)

## Advantages

- O(1) push and pop operations
- No resizing required
- Memory is allocated as needed
- No wasted capacity
- Can grow until available memory is exhausted

## Disadvantages

- Extra memory required for node references
- No random access (must traverse the stack)
- Less cache-friendly than an array-backed stack
- More memory allocations than an array-backed implementation

## Array-backed vs Linked-list-backed Stack

| Array-backed Stack | Linked-list-backed Stack |
|--------------------|--------------------------|
| Stores elements in an array | Stores elements in linked nodes |
| `push()` is **O(1)** amortized | `push()` is **O(1)** |
| Occasionally resizes | Never resizes |
| Better cache locality | More memory allocations |
| May contain unused capacity | Uses only the memory required |
