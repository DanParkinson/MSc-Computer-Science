from __future__ import annotations

from typing import Any


def _sift_down(values: list[Any], start_index: int, heap_size: int ) -> None:
    """
    Restore the max-heap property by moving a value down the heap.

    Logic:
        - Compare the current value with its children.
        - Select the larger child.
        - Swap when the child is larger than the current value.
        - Continue until the heap property is restored.

    Requirements:
        - The left and right subtrees must already satisfy the
          max-heap property.
        - 'heap_size' marks the end of the active heap.

    Time Complexity:
        O(log n)

    Space Complexity:
        O(1)
    """
    current_index = start_index

    while True:
        left_index = (2 * current_index) + 1
        right_index = (2 * current_index) + 2
        largest_index = current_index

        if (left_index < heap_size and values[left_index] > values[largest_index]):
            largest_index = left_index

        if (right_index < heap_size and values[right_index] > values[largest_index]):
            largest_index = right_index

        if largest_index == current_index:
            break

        values[current_index], values[largest_index] = (
            values[largest_index],
            values[current_index],
        )

        current_index = largest_index


def heapify(values: list[Any]) -> list[Any]:
    """
    Convert a list into a max heap.

    Logic:
        - Leaf nodes already satisfy the heap property.
        - Begin at the final parent node.
        - Sift each parent down towards the root.
        - After every parent has been processed, the list forms
          a valid max heap.

    Requirements:
        - The values must support comparison using >.

    Example:
        Input:
            [8, 3, 10, 1, 6]

        Possible max heap:
            [10, 6, 8, 1, 3]

        Tree representation:

                10
               /  \
              6    8
             / \
            1   3

    Returns:
        The same list arranged as a max heap.

    Time Complexity:
        O(n)

    Space Complexity:
        O(1), because the list is modified in place.
    """
    heap_size = len(values)

    final_parent_index = (heap_size // 2) - 1

    for index in range(final_parent_index, -1, -1):
        _sift_down(values, index, heap_size)

    return values


def heap_sort(values: list[Any]) -> list[Any]:
    """
    Sort a list in ascending order using heap sort.

    Logic:
        1. Convert the list into a max heap.
        2. Swap the largest value at the root with the final value
           in the active heap.
        3. Reduce the active heap size by one.
        4. Restore the max-heap property.
        5. Repeat until the list is sorted.

    Requirements:
        - The values must support comparison using >.

    Example:
        Input:
            [8, 3, 10, 1, 6]

        After heapify:
            [10, 6, 8, 1, 3]

        Output:
            [1, 3, 6, 8, 10]

    Returns:
        The sorted list.

    Time Complexity:
        Best: O(n log n)
        Average: O(n log n)
        Worst: O(n log n)

    Space Complexity:
        O(1), because the list is sorted in place.
    """
    heapify(values)

    # Move the largest value to the end of the active heap.
    for end_index in range(len(values) - 1, 0, -1):
        values[0], values[end_index] = (
            values[end_index],
            values[0],
        )

        # Restore the heap property without including the sorted suffix.
        _sift_down(values, 0, end_index)

    return values


if __name__ == "__main__":
    numbers = [8, 3, 10, 1, 6]

    print("Original:")
    print(numbers)

    heap_values = numbers.copy()
    print("\nMax heap:")
    print(heapify(heap_values))

    sorted_values = numbers.copy()
    print("\nSorted:")
    print(heap_sort(sorted_values))