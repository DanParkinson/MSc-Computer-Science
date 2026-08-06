from typing import Any

def quick_sort(values: list[Any]) -> list[Any]:
    """
    Sort a list in ascending order using quick sort.

    Logic:
        1. Choose a pivot value.
        2. Partition the remaining values into:
            - values less than the pivot
            - values greater than or equal to the pivot
        3. Recursively sort each partition.
        4. Combine the sorted left partition, pivot and sorted right
           partition.

    Example:
        Input:
            [8, 3, 6, 2, 7, 1]

        Pivot:
            2

        Left:
            [1]

        Right:
            [8, 3, 6, 7]

        Continue recursively.

        Output:
            [1, 2, 3, 6, 7, 8]

    Returns:
        A new sorted list.

    Time Complexity:
        Best: O(n log n)
        Average: O(n log n)
        Worst: O(n²)

    Space Complexity:
        Average: O(log n)
        Worst: O(n)
    """

    if len(values) <= 1:
        return values.copy()

    # choose a pivot, can be whichever index you want
    pivot = values[0]

    left_partition: list[Any] = []
    right_partition: list[Any] = []

    for value in values[1:]:
        if values < pivot:
            left_partition.append(value)
        else:
            right_partition.append(value)

    return (
        quick_sort(left_partition) + [pivot] + quick_sort(right_partition)
    )