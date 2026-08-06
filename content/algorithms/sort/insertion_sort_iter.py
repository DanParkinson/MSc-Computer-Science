from typing import Any


def insertion_sort(values: list[Any]) -> list[Any]:
    """
    Sort a list in ascending order using insertion sort.

    Logic:
        - Treat the first value as a sorted section.
        - Take the next unsorted value.
        - Compare it with the values to its left.
        - Swap it backwards until it reaches its correct position.
        - Repeat until the entire list is sorted.

    Example:
        Input:
            [2, 6, 5, 1, 3, 4]

        Output:
            [1, 2, 3, 4, 5, 6]

    Returns:
        The sorted list.

    Time Complexity:
        Best: O(n), when the list is already sorted.
        Average: O(n²)
        Worst: O(n²)

    Space Complexity:
        O(1), because the list is sorted in place.
    """
    for current_index in range(1, len(values)):

        # Remember the value that needs inserting.
        value_to_insert = values[current_index]

        # Move backwards through the sorted section.
        while (
            current_index > 0
            and values[current_index - 1] > value_to_insert
        ):
            values[current_index], values[current_index - 1] = (
                values[current_index - 1],
                values[current_index],
            )

            current_index -= 1

    return values


if __name__ == "__main__":
    numbers = [2, 6, 5, 1, 3, 4]

    print(insertion_sort(numbers))