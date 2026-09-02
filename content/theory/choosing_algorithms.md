# Searching & Traversal Algorithms

Choose a search algorithm based on:

1. **How the data is structured**
2. **What you are trying to find**
3. **Properties of the data** — sorted, weighted, unweighted, etc.

# Arrays / Lists

## Linear Search

Checks elements one at a time until the target is found.

### Use When

- Data is **unsorted**
- Dataset is small
- Only performing occasional searches
- No useful ordering exists

### Complexity

| Case | Time |
|---|---|
| Best | `O(1)` |
| Average | `O(n)` |
| Worst | `O(n)` |

### Pros

- Works on unsorted data
- Very simple
- No preprocessing required

### Cons

- Slow for large datasets
- May need to inspect every element

## Binary Search

Repeatedly divides the search space in half.

### Requirement

> **The data must be sorted.**

### Use When

- Data is sorted
- Fast lookup is required
- Random access to the middle element is available

### Complexity

| Case | Time |
|---|---|
| Best | `O(1)` |
| Worst | `O(log n)` |

### Pros

- Very fast for large sorted datasets
- Eliminates half of the remaining data each step

### Cons

- Requires sorted data
- Maintaining sorted order may have a cost
- Not well suited to structures where accessing the middle is expensive

# Linked Lists

## Linear Search

Start at the head and follow pointers until the target is found or the end is reached.

### Complexity

\[
O(n)
\]

### Why Not Binary Search?

A linked list does not provide efficient random access.

To reach the middle element, nodes must be traversed:

\[
O(n)
\]

Therefore binary search loses its main advantage.

### Best Choice

\[
\boxed{\text{Linked List} \rightarrow \text{Linear Search}}
\]

# Hash Tables

## Hash Lookup

Use the key's hash value to determine where the value should be stored.

### Complexity

| Case | Time |
|---|---|
| Average | `O(1)` |
| Worst | `O(n)` |

### Use When

- Fast lookup by key is required
- Exact matching is required
- Ordering is not important

### Pros

- Very fast average lookup
- Fast insertion and deletion on average

### Cons

- Collisions must be handled
- Worst case can become `O(n)`
- Does not naturally maintain sorted order

# Binary Search Trees

## BST Search

Compare the target with the current node:

- smaller → search left
- larger → search right
- equal → found

### Complexity

| Tree | Search |
|---|---|
| Balanced BST | `O(log n)` |
| Highly unbalanced BST | `O(n)` |

### Use When

- Data needs to remain ordered
- Searching, insertion and deletion are required
- Tree is reasonably balanced

### Pros

- Uses ordering to avoid searching every node
- Balanced trees provide efficient search
- Supports ordered traversal

### Cons

- Performance depends on tree shape
- An unbalanced BST can behave like a linked list

# Graphs

Graphs require different algorithms depending on what you are trying to achieve.

The most important distinction for shortest-path problems is:

\[
\boxed{\text{Unweighted vs Weighted}}
\]

## Depth-First Search - DFS

DFS explores one path as deeply as possible before backtracking.

Common implementation:

\[
\boxed{\text{Stack / Recursion}}
\]

### Use When

- Exploring or traversing a graph
- Checking whether a path exists
- Exploring connected components
- Detecting certain graph structures/cycles
- Backtracking-style problems
- Depth-first exploration is useful

### Complexity

Using an adjacency list:

\[
O(V+E)
\]

where:

- `V` = vertices
- `E` = edges

### Pros

- Simple traversal
- Memory efficient for some graph shapes
- Useful for structural graph problems
- Natural recursive implementation

### Cons

- Does **not** normally guarantee the shortest path
- Can explore a long/deep path before a much shorter one
- Recursive implementations can have stack-depth issues

### Remember

\[
\boxed{\text{DFS} \neq \text{Shortest Path Algorithm}}
\]

## Breadth-First Search - BFS

BFS explores the graph **level by level**.

Common implementation:

\[
\boxed{\text{Queue}}
\]

It visits vertices one edge away, then two edges away, then three, etc.

### Use When

- Traversing a graph
- Finding shortest paths in an **unweighted graph**
- Finding shortest paths when **all edges have equal weight**
- Finding minimum number of edges between vertices
- Level-by-level exploration

### Complexity

Using an adjacency list:

\[
O(V+E)
\]

### Pros

- Finds shortest paths in unweighted graphs
- Finds the minimum number of edges
- Simple and efficient

### Cons

- Standard BFS does not handle arbitrary edge weights
- Can require significant memory because it stores the frontier

## BFS With Equal Edge Weights

A graph may technically be weighted while BFS is still appropriate.

If every edge has the same weight `w`:

\[
\text{path cost}
=
\text{number of edges}\times w
\]

Therefore minimising the number of edges also minimises total cost.

So:

\[
\boxed{\text{All Equal Weights} \rightarrow \text{BFS can be used}}
\]

This is an important exception to:

> "BFS is only for unweighted graphs."

A better rule is:

> BFS works when traversing every edge has the **same cost**.

## Dijkstra's Algorithm

Dijkstra finds shortest paths from a source vertex in a weighted graph.

### Use When

- Graph is weighted
- Edge weights can differ
- Edge weights are **non-negative**
- Shortest weighted paths are required

### Basic Idea

Repeatedly process the unvisited vertex with the smallest known distance and relax its outgoing edges.

### Complexity

Depends on the implementation.

A common implementation using an adjacency list and priority queue is:

\[
O((V+E)\log V)
\]

Often written as:

\[
O(E\log V)
\]

for typical connected graphs.

### Pros

- Handles different edge weights
- Finds shortest paths from one source
- Efficient with a priority queue

### Cons

- More complex than BFS
- Cannot correctly handle negative-weight edges
- Unnecessary when all edges have equal cost

## Bellman-Ford

Finds shortest paths in weighted graphs and can handle **negative edge weights**.

### Use When

- Edge weights can be negative
- Shortest paths are required
- Negative-cycle detection is useful

### Complexity

\[
O(VE)
\]

### Pros

- Handles negative edge weights
- Can detect reachable negative-weight cycles

### Cons

- Much slower than Dijkstra for many graphs

### Important

If a reachable negative cycle exists, a finite shortest path may not exist because repeatedly travelling around the cycle can continually reduce the path cost.

# Graph Shortest-Path Decision

| Graph / Problem | Appropriate Algorithm | Why |
|---|---|---|
| Unweighted graph | **BFS** | Minimises number of edges |
| All edges have equal weight | **BFS** | Fewest edges = lowest total cost |
| Different non-negative weights | **Dijkstra** | Accounts for different edge costs |
| Negative edge weights | **Bellman-Ford** | Supports negative weights |
| General traversal / exploration | **BFS or DFS** | Both visit reachable vertices |
| Need depth-first exploration | **DFS** | Explores deeply before backtracking |
| Need level-by-level exploration | **BFS** | Explores by distance in edges |

---

# BFS vs DFS

| | BFS | DFS |
|---|---|---|
| Main structure | Queue | Stack / recursion |
| Exploration | Level by level | Depth first |
| Graph traversal | Yes | Yes |
| Unweighted shortest path | **Yes** | No guarantee |
| Equal-weight shortest path | **Yes** | No guarantee |
| Finds reachable vertices | Yes | Yes |
| Typical time | `O(V + E)` | `O(V + E)` |

---

# Things to Consider in the Exam

Before choosing an algorithm, ask:

- **What structure is the data stored in?**
  - Array?
  - Linked list?
  - Hash table?
  - Tree?
  - Graph?

- **What am I trying to do?**
  - Find an exact value?
  - Traverse everything?
  - Check whether something is reachable?
  - Find a shortest path?
  - Find the minimum number of edges?

- **Does the data have useful properties?**
  - Is it sorted?
  - Is the tree balanced?
  - Is the graph weighted?
  - Are all edge weights equal?
  - Can edge weights be negative?

- **What guarantees does the algorithm provide?**
  - Finding *a* path is not necessarily finding the **shortest** path.
  - Traversing every vertex does not mean the algorithm solves shortest paths.

# Quick Selection Guide

| Data Structure | Situation | Algorithm |
|---|---|---|
| Array / List | Unsorted | Linear Search |
| Array / List | Sorted | Binary Search |
| Linked List | Search | Linear Search |
| Hash Table | Key lookup | Hash Lookup |
| Balanced BST | Ordered search | BST Search |
| Graph | General traversal | BFS / DFS |
| Graph | Unweighted shortest path | BFS |
| Graph | Equal-weight shortest path | BFS |
| Graph | Different non-negative weights | Dijkstra |
| Graph | Negative weights | Bellman-Ford |
