from typing import Any


def selection_sort(values: list[Any]) -> list[Any]:
    """
    Sort a list in ascending order using selection sort.

    Logic:
        - Divide the list into a sorted and an unsorted section.
        - Find the smallest value in the unsorted section.
        - Swap it with the first unsorted position.
        - Repeat until the entire list is sorted.

    Requirements:
        - The values must support comparison using <.

    Example:
        Input:
            [2, 6, 5, 1, 3, 4]

        Output:
            [1, 2, 3, 4, 5, 6]

    Returns:
        The sorted list.

    Time Complexity:
        Best: O(n²)
        Average: O(n²)
        Worst: O(n²)

    Space Complexity:
        O(1), because the list is sorted in place.
    """
    for current_index in range(len(values) - 1):

        # Assume the first unsorted value is the smallest.
        minimum_index = current_index

        # Search the remaining unsorted values.
        for search_index in range(current_index + 1, len(values)):
            if values[search_index] < values[minimum_index]:
                minimum_index = search_index

        # Swap the current value with the smallest value found.
        values[current_index], values[minimum_index] = (
            values[minimum_index],
            values[current_index],
        )

    return values


if __name__ == "__main__":
    numbers = [2, 6, 5, 1, 3, 4]

    print(selection_sort(numbers))