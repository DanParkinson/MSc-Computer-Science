"""
Hash Function

A simple polynomial rolling hash function.

This algorithm converts a string key into a valid index within
a hash table.

Algorithm:
    1. Convert each character into its Unicode value.
    2. Combine the values into a single hash value.
    3. Apply modulo to produce a valid table index.

Example:

    Key:
        "cat"

    Calculations:

        hash = 0

        hash = (0 * 31) + ord('c')
             = 99

        hash = (99 * 31) + ord('a')
             = 3166

        hash = (3166 * 31) + ord('t')
             = 98262

        index = 98262 % 10
              = 2

The key "cat" would therefore be stored at bucket 2.

Time Complexity:
    O(number of characters in key)
"""


def hash_string(key: str, table_size: int) -> int:
    """
    Convert a string into a valid hash table index.

    Requirements:
        - 'key' must be a string.
        - 'table_size' must be greater than 0.

    Returns:
        An integer between 0 and table_size - 1.
    """
    if table_size <= 0:
        raise ValueError("Table size must be greater than 0.")

    hash_value = 0

    for character in key:
        hash_value = (hash_value * 31) + ord(character)

    return hash_value % table_size


if __name__ == "__main__":

    TABLE_SIZE = 10

    keys = [
        "cat",
        "dog",
        "apple",
        "banana",
        "hello",
    ]

    print(f"Table Size: {TABLE_SIZE}\n")

    for key in keys:
        index = hash_string(key, TABLE_SIZE)

        print(f"{key:<10} -> Bucket {index}")