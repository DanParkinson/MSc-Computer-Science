# Hash Table (Open Addressing)

## Definition

A hash table is a non-linear data structure that stores **key-value pairs**.

Each key is passed through a **hash function** to determine which bucket it should be stored in.

Unlike separate chaining, **open addressing stores every entry directly inside the hash table itself**. When a collision occurs, the table searches for another empty bucket using a probing strategy.

## Relationship to Hash Functions

A hash table does not decide where data is stored itself.

Instead, it uses a hash function.

```text
Key
 │
 ▼
Hash Function
 │
 ▼
Bucket Index
 │
 ▼
Hash Table Bucket
```

For example:

```text
Key = "cat"

↓

Hash Function

↓

Bucket 3

↓

Store ("cat", value) in bucket 3
```

## Entry Structure

Each occupied bucket stores a single key-value pair.

```text
+------+-------+
| Key  | Value |
+------+-------+
```

Unlike separate chaining, buckets do **not** contain lists.

## Bucket Structure

The hash table is simply an array of buckets.

Each bucket contains either:

- An entry
- An empty bucket (`None`)
- A deleted marker (optional implementation)

Example:

```text
Index

0 → None
1 → ("cat", 5)
2 → None
3 → ("dog", 8)
4 → None
```

## Open Addressing

When a collision occurs, the algorithm searches for another empty bucket.

Example:

```text
Table Size = 5

Hash("cat") = 2

Hash("dog") = 2
```

Bucket 2 is already occupied.

Using **linear probing**, the algorithm checks:

```text
Bucket 2

↓

Occupied

↓

Bucket 3

↓

Empty

↓

Store ("dog", 8)
```

## Linear Probing

Linear probing checks the next bucket until an empty one is found.

```text
Index

2

↓

3

↓

4

↓

0

↓

1
```

When the end of the table is reached, the search wraps around to the beginning.

## Collision

A collision occurs when two different keys produce the same bucket index.

Example:

```text
Hash("cat") = 2

Hash("dog") = 2
```

Instead of storing both entries in one bucket, open addressing searches for another empty bucket.

## Clustering

Linear probing can produce **primary clustering**.

Example:

```text
Index

0 → None
1 → ("cat", 5)
2 → ("dog", 8)
3 → ("bird", 2)
4 → None
```

As more collisions occur, groups of occupied buckets become larger.

Searching becomes slower because more buckets must be checked.

## Operations

| Operation | Description | Average | Worst |
|-----------|-------------|:-------:|:-----:|
| `insert(key, value)` | Insert or update a key-value pair | **O(1)** | **O(n)** |
| `get(key)` | Return the value for a key | **O(1)** | **O(n)** |
| `contains(key)` | Check whether a key exists | **O(1)** | **O(n)** |
| `remove(key)` | Delete a key-value pair | **O(1)** | **O(n)** |
| `is_empty()` | Check whether the table is empty | **O(1)** | **O(1)** |
| `size()` | Return the number of stored entries | **O(1)** | **O(1)** |

## Load Factor

The load factor measures how full the table is.

```text
Load Factor = Number of Entries / Number of Buckets
```

Example:

```text
Entries = 6

Buckets = 8

Load Factor = 0.75
```

As the load factor increases:

- More probing is required.
- Searching becomes slower.
- Clustering increases.

Open addressing is usually resized before the table becomes completely full.

## Resizing

When the load factor exceeds a chosen threshold:

1. Create a larger table.
2. Recalculate each key's bucket index.
3. Reinsert every entry.

This process is called **rehashing**.

## Characteristics

- Stores key-value pairs.
- Uses a hash function to determine storage location.
- Handles collisions using probing.
- Stores entries directly in the table.
- Does not maintain sorted order.

## Advantages

- No additional linked lists or buckets required.
- Better memory locality.
- Cache-friendly due to contiguous storage.
- Simple structure.

## Disadvantages

- Performance decreases as the table fills.
- Suffers from clustering.
- Deletion is more complicated.
- Requires resizing before the table becomes full.

## Separate Chaining vs Open Addressing

| Separate Chaining | Open Addressing |
|-------------------|-----------------|
| Uses buckets containing multiple entries | Stores one entry per bucket |
| Handles collisions with lists | Handles collisions by probing |
| Simple deletion | More complex deletion |
| Uses more memory | Uses less memory |
| Performance degrades gradually | Performance drops rapidly as load factor increases |
