# Hash Functions

## Definition

A hash function is an algorithm that converts a key into an integer called a **hash value** or **hash code**.

The hash value is then used to determine where an item should be stored inside a hash table.

```text
Key
 │
 ▼
Hash Function
 │
 ▼
Hash Value
 │
 ▼
Hash Table Index
```

## Purpose

The purpose of a hash function is to:

- Convert keys into array indexes.
- Allow fast insertion, searching and deletion.
- Distribute values evenly throughout a hash table.
- Minimise collisions.

## Basic Example

Suppose a hash table has 10 buckets.

A simple hash function might be:

```text
Index = Key mod Table Size
```

Example:

```text
Key = 27

27 mod 10 = 7

Store the value at index 7.
```

## String Example

Hash functions also work with strings.

For example:

```text
"apple"

↓

Convert each character into a numeric value.

↓

Perform calculations.

↓

Hash Value = 523847

↓

523847 mod Table Size
```

Python performs this automatically using its built-in `hash()` function.

## Hash Values

A hash value is the integer produced by a hash function.

Example:

```text
Key

"apple"

↓

Hash Function

↓

876345192

↓

876345192 mod 10

↓

Bucket 2
```

The hash value itself is usually much larger than the table size.

The final array index is normally calculated using the modulo operator.

## Modulo Operation

Most hash tables convert a hash value into an array index using modulo.

```text
Index = Hash Value mod Table Size
```

Example:

```text
Hash Value = 12345

Table Size = 16

12345 mod 16 = 9

Store at index 9.
```

## Good Hash Functions

A good hash function should:

- Produce the same output for the same key.
- Produce different outputs for different keys whenever possible.
- Distribute values evenly across the table.
- Execute quickly.
- Minimise collisions.

## Deterministic

Hash functions are deterministic.

This means the same key always produces the same hash value.

Example:

```text
hash("apple")

↓

523847
```

Calling the function again with the same input always produces the same result.

## Hashable Objects

A hashable object is an object whose hash value never changes during its lifetime.

Examples of hashable objects in Python:

- Integers
- Strings
- Floats
- Tuples (containing only hashable objects)

Examples of non-hashable objects:

- Lists
- Dictionaries
- Sets

These cannot be used as dictionary keys because they are mutable.

## Collisions

A collision occurs when two different keys produce the same array index.

Example:

```text
Table Size = 10

27 mod 10 = 7

37 mod 10 = 7
```

Both keys map to bucket 7.

Hash tables must use a collision resolution strategy to store both values.

Common techniques include:

- Separate Chaining
- Open Addressing

## Load Factor

The load factor measures how full a hash table is.

```text
Load Factor = Number of Stored Items / Number of Buckets
```

Example:

```text
Items = 8

Buckets = 10

Load Factor = 0.8
```

As the load factor increases, collisions become more frequent.

Many hash tables resize themselves automatically when the load factor exceeds a chosen threshold.

## Characteristics

- Deterministic
- Fast to compute
- Maps keys to array indexes
- Supports efficient searching
- May produce collisions
- Used by hash tables, dictionaries and sets

## Important Notes

A hash function does **not** guarantee unique outputs.

Different keys can produce the same hash value or the same table index.

This is why every hash table requires a collision resolution strategy.