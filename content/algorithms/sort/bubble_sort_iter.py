from typing import Any


def bubble_sort(values: list[Any]) -> list[Any]:
    """
    Sort a list in ascending order using bubble sort.

    Logic:
        - Compare each pair of neighbouring values.
        - Swap them if they are in the wrong order.
        - Continue making passes through the list until
          a complete pass requires no swaps.

    Example:
        Input:
            [1, 6, 5, 4, 3, 2]

        Output:
            [1, 2, 3, 4, 5, 6]

    Returns:
        The sorted list.

    Time Complexity:
        Best: O(n)
        Average: O(n²)
        Worst: O(n²)

    Space Complexity:
        O(1)
    """
    swapped = True

    while swapped:
        swapped = False

        for index in range(len(values) - 1):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = (
                    values[index + 1],
                    values[index],
                )
                swapped = True

    return values


if __name__ == "__main__":
    numbers = [1, 6, 5, 4, 3, 2]

    print(bubble_sort(numbers))