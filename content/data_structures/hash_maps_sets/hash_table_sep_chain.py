from __future__ import annotations
from typing import Any

from algorithms.hash_map_sets.hash_func import hash_string

class HashEntry:
    """
    A key-value pair stroed inside a hash-table bucket.

    Each entry stores:
        - '_key': The key used for hashing and lookup.
        '_value': the value associated with teh key.
    """

    def __init__(self, key:str, value: Any) -> None:
        self._key = key
        self._value = value

    @property
    def key(self) -> str:
        """Return the entry's key"""
        return self._key

    @property
    def value(self) -> Any:
        """Return  the value associated with the key"""
        return self._value

    @value.setter
    def value(self, new_value: Any) -> None:
        """set the vale associated with the key"""
        self._value = new_value

class ChainedHashTable:
    """
    A hash tables resolves collisions using seperate chaining.

    Logic:
        - '_buckets' is the underlying array of buckets
        - Each bucket is a list containing zero or more HashEntry objects.
        - A hash function converts each key into a bucket index.
        - Different keys may produce the same index.
        - Colliding entries are stored together in the same bucket.
        - '_size' stores the number of key-value pairs.
        - '_capacity' stores the number of buckets.

    Methods:
        _Index:
            Convert a key into a valid bucket index.

        Insert:
            Add a new key-value pair or update an existing key.

        Get:
            Return the value associated with a key.

        Contains:
            Return True if a key exists.

        Remove:
            Delete a key-value pair.

        _Load Factor:
            Return the number of entries divided by the capacity.

        _Resize:
            Create a larger table and rehash every existing entry.

    """
    def __init__(self, capacity: int = 8) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be greater than 0.")

        self._capacity: int = capacity
        self._size: int = 0

        self._buckets: list[list[HashEntry]] = [
            [] for _ in range(capacity)
        ]

    def is_empty(self) -> bool:
        """
        Return True if the hash table contains no entries.

        Time Complexity: O(1)
        """
        return self._size == 0

    def size(self) -> int:
        """
        Return the number of stored key-value pairs.

        Time Complexity: O(1)
        """
        return self._size

    def _index(self, key: str) -> int:
        """
        Convert a key into a valid bucket index.

        Requirements:
            - The key must be a string.

        Time Complexity:
            O(k), where k is the length of the key.
        """
        hash_value = 0

        for character in key:
            hash_value = (hash_value * 31) + ord(character)

        return hash_value % self._capacity

    def insert(self, key: str, value: Any) -> None:
        """
        Insert a new value into its correct bucket.

        Logic:
            - hash the value by finding the index
            - place the value insdie the bucket with the appropriate key
        Time Complexity:
            Average: O(1)
            Worst: O(n), when many entries are stored in one bucket.
        """

        index = self._index(key)
        bucket = self._buckets[index]

        for entry in bucket:
            if entry.key == key:
                entry.value = value
                return

        bucket.append(HashEntry(key, value))
        self._size += 1

    def get(self, key: str) -> Any:
        """
        Return the value associated with a given key if it exists.

        Logic:
            1. Convert the key into a bucket index.
            2. Search the bucket for the key.
            3. Return the associated value.
            4. Raise a KeyError if the key does not exist.
        Time Complexity:
            Average: O(1)
            Worst: O(n)
        """
        index = self._index(key)
        bucket = self._buckets[index]

        for entry in bucket:
            if entry.key == key:
                return entry.value

        raise KeyError(f" {key} was not found in the hash table.")

    def contains(self, key: str) -> bool:
        """
        Return True if a key exists in the hash table.

        Logic:
            1. Convert the key into a bucket index.
            2. Search the bucket for the key.
            3. Return True if the key is found.
            4. Otherwise return False.

        Time Complexity:
            Average: O(1)
            Worst: O(n), when many entries are stored in one bucket.
        """

        index = self._index(key)
        bucket = self._buckets[index]

        for entry in bucket:
            if entry.key == key:
                return True

        return False

    def remove(self, key: Any) -> None:
        """
        Remove a key-value pair from the hash table.

        Logic:
            1. Convert the key into a bucket index.
            2. Search the bucket for the key.
            3. Remove the matching entry.
            4. Decrease the table size.
            5. Raise a KeyError if the key does not exist.
        Time Complexity:
            Average: O(1)
            Worst: O(n), when many entries are stored in one bucket.
        """

        index = self._index(key)
        bucket = self._buckets[index]

        for entry, entry_index in enumerate(bucket):
            if entry.key == key:
                bucket.pop(entry_index)
                self._size -= 1
                return

        raise KeyError(f"{key} was not found in the hash table.")

    def _load_factor(self) -> float:
        """
        Return the current load factor of the hash table.

        Logic:
            Load Factor =
                Number of Stored Entries / Number of Buckets

        Returns:
            A floating-point value representing how full the table is.

        Time Complexity:
            O(1)
        """
        return self._size / self._capacity

    def _resize(self) -> None:
        """
        Double the capacity of the hash table and rehash all entries.

        Logic:
            1. Store the current buckets.
            2. Create a new bucket array with double the capacity.
            3. Reset the size.
            4. Reinsert every existing entry.

        Time Complexity:
            O(n), where n is the number of stored entries.
        """
        old_buckets = self._buckets

        self._capacity *= 2
        self._buckets = [
            [] for _ in range(self._capacity)
        ]

        self._size = 0

        for bucket in old_buckets:
            for entry in bucket:
                self.insert(entry.key, entry.value)

    def __str__(self) -> str:
        """
        Return a readable representation of the hash table.
        """
        lines: list[str] = []

        for index, bucket in enumerate(self._buckets):
            entries = ", ".join(
                f"({entry.key}: {entry.value})"
                for entry in bucket
            )

            lines.append(f"Bucket {index}: [{entries}]")

        return "\n".join(lines)