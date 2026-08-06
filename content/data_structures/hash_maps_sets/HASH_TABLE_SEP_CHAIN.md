# Hash Table (Separate Chaining)

## Definition

A hash table is a non-linear data structure that stores **key-value pairs**.

Each key is passed through a **hash function** to determine which bucket it should be stored in.

Separate chaining resolves collisions by storing multiple entries within the same bucket.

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

## Node Structure

Unlike linked lists or trees, a hash table stores **entries**.

Each entry contains:

- Key
- Value

```text
+------+-------+
| Key  | Value |
+------+-------+
```

## Bucket Structure

The hash table itself is an array of buckets.

Each bucket stores zero or more entries.

```text
Bucket 0 → [ ]

Bucket 1 → [ ("cat", 5) ]

Bucket 2 → [ ]

Bucket 3 → [ ("dog", 8), ("bird", 2) ]
```

Bucket 3 contains two entries because both keys produced the same bucket index.

## Separate Chaining

Separate chaining handles collisions by storing multiple entries inside the same bucket.

Example:

```text
Table Size = 5

Hash("cat") = 3

Hash("dog") = 3
```

Both keys map to bucket 3.

Instead of overwriting the existing value:

```text
Bucket 3

↓

+--------------+
| cat : 5      |
| dog : 8      |
+--------------+
```

Both entries are stored together.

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

- More collisions occur.
- Buckets become longer.
- Searching becomes slower.

Many implementations resize the table when the load factor exceeds a threshold (commonly 0.75).

## Resizing

When the table becomes too full:

1. Create a larger bucket array.
2. Recalculate every key's bucket index.
3. Insert every entry into the new table.

This process is called **rehashing**.

## Characteristics

- Stores key-value pairs.
- Uses a hash function to determine storage location.
- Handles collisions using separate chaining.
- Fast average-case searching, insertion and deletion.
- Does not maintain sorted order.

## Advantages

- Average O(1) insertion.
- Average O(1) searching.
- Average O(1) deletion.
- Simple collision handling.
- Can store multiple entries in the same bucket.

## Disadvantages

- Performance depends on a good hash function.
- Collisions can reduce performance.
- Requires additional memory for buckets.
- Worst-case operations become O(n).

## Separate Chaining vs Open Addressing

| Separate Chaining | Open Addressing |
|-------------------|-----------------|
| Stores multiple entries in each bucket | Stores one entry per bucket |
| Uses buckets (often linked lists) | Searches for another empty bucket |
| Simple deletion | Deletion is more complex |
| Uses more memory | Uses less memory |
| Performance degrades gracefully with collisions | Performance drops quickly as the table fills |
