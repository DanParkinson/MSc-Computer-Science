from typing import Any

def merge_sort(values: list[Any]) -> list[Any]:
    """
    Sort a list in ascending order using merge sort. 

    Logic:
        - Divide the list into two halves.
        - Recursivley sort each half.
        - Merge the two sorted halves.
        - Return the merged result.

    Example:
        Input:
            [ 8, 3, 6, 2, 7, 1]
        
        Divide:
            [ 8, 3, 6] and [2,7,1]

            [8, 3] [6] and [2,7] [1]

            [8] [3] [6] [2] [7] [1]
    merge      |       |       |
            [3, 8]  [2, 6]  [1, 7]

            [2, 3, 6, 8]    [1, 7]

            [1, 2, 3, 6, 7, 8]    
        
        Output:
            [1,2,3,6,7,8]

    Time Complexity:
        Best: O(n log n)
        Average: O(n log n)
        Worst: O(n log n)

    Space Complexity:
        O(n), because new lists are created during merging.
    """

    if len(values) <= 1:
        return values.copy()

    middle_index = len(values) // 2

    left_half = merge_sort(values[:middle_index])
    right_half = merge_sort(values[middle_index:])

    return merge(left_half, right_half)

def merge(left_values: list[Any], right_values:list[Any]) -> list[Any]:
    """
    Merge two sorted lists into one sorted list.

    Requirements:
        - 'left_values' must already be sorted.
        - 'right_values' must already be sorted.

    Example:
        Input:
            left_values = [2, 5, 8]
            right_values = [1, 3, 7]

        Output:
            [1, 2, 3, 5, 7, 8]

    Returns:
        A new sorted list containing all values from both inputs.

    Time Complexity:
        O(n + m), where n and m are the lengths of the input lists.

    Space Complexity:
        O(n + m)
    """

    merged_values: list[Any] = []

    left_index = 0
    right_index = 0

    # start at index 0 for each half, grab the smaller value,
    # incerease the index for the next comparison
    while( left_index < len(left_values) and right_index < right_values):
        if left_values[left_index] <= right_values[right_index]:
            merged_values.append(left_values[left_index])
            left_index +=1
        else:
            merged_values.apped(right_values[right_index])
            right_index +=1

    # for values that are left over if an index reaches the end
    # of its respective half
    merged_values.extend(left_values[left_index:])
    merged_values.extend(right_values[right_index:])

    return merged_values