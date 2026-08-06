from __future__ import annotations

from typing import Any, Literal


class BinaryHeap:
    """
    An array-backed binary heap.

    Logic:
        - '_heap' stores the values in a Python list.
        - '_heap_type' determines whether the heap is a min heap
          or a max heap.
        - The heap is always a complete binary tree.
        - Parent and child relationships are calculated using indexes.

    Index Relationships:
        Parent:
            (index - 1) // 2

        Left Child:
            (2 * index) + 1

        Right Child:
            (2 * index) + 2

    Min Heap Property:
        Every parent is less than or equal to its children.

    Max Heap Property:
        Every parent is greater than or equal to its children.

    Methods:
        Insert:
            Add a value to the end of the array and sift it upwards.

        Remove Root:
            Remove and return the minimum or maximum value.

        Peek:
            Return the root value without removing it.

        _Sift Up:
            Move a newly inserted value upwards until the heap
            property is restored.

        _Sift Down:
            Move the root value downwards until the heap property
            is restored.

        Is Empty:
            Return True when the heap contains no values.

        Size:
            Return the number of values in the heap.
    """

    def __init__(self, heap_type: Literal["min", "max"] = "min" ) -> None:
        if heap_type not in ("min", "max"):
            raise ValueError("Heap type must be 'min' or 'max'.")

        self._heap: list[Any] = []
        self._heap_type = heap_type

    def is_empty(self) -> bool:
        """
        Return True if the heap contains no values.

        Time Complexity: O(1)
        """
        return len(self._heap) == 0

    def size(self) -> int:
        """
        Return the number of values in the heap.

        Time Complexity: O(1)
        """
        return len(self._heap)

    def peek(self) -> Any:
        """
        Return the root value without removing it.

        For a min heap, this is the minimum value.
        For a max heap, this is the maximum value.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The heap is empty.")

        return self._heap[0]

    def insert(self, value: Any) -> None:
        """
        Insert a value into the heap.

        Logic:
            1. Add the value to the end of the array.
            2. Sift the value upwards until the heap property
               is restored.

        Requirements:
            - All stored values must support comparison.

        Example:
            Min heap before:

                [5, 10, 8, 20]

            Insert:
                3

            Before sifting:

                [5, 10, 8, 20, 3]

            After sifting:

                [3, 5, 8, 20, 10]

        Time Complexity: O(log n)

        Space Complexity: O(1)
        """
        self._heap.append(value)
        self._sift_up(len(self._heap) - 1)

    def remove_root(self) -> Any:
        """
        Remove and return the root value.

        Logic:
            1. Store the root value.
            2. Remove the final value from the array.
            3. Move that final value to the root.
            4. Sift it down until the heap property is restored.

        Returns:
            The minimum value for a min heap.
            The maximum value for a max heap.

        Time Complexity: O(log n)

        Space Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("The heap is empty.")

        root_value = self._heap[0]
        final_value = self._heap.pop()

        if not self.is_empty():
            self._heap[0] = final_value
            self._sift_down(0)

        return root_value

    def _sift_up(self, index: int) -> None:
        """
        Move a value upwards until the heap property is restored.

        Logic:
            - Compare the current value with its parent.
            - Swap them if the current value should come before
              the parent.
            - Continue until the root is reached or no swap is needed.

        Time Complexity: O(log n)

        Space Complexity: O(1)
        """
        while index > 0:
            parent_index = self._parent_index(index)

            if not self._comes_before(
                self._heap[index],
                self._heap[parent_index],
            ):
                break

            self._heap[index], self._heap[parent_index] = (
                self._heap[parent_index],
                self._heap[index],
            )

            index = parent_index

    def _sift_down(self, index: int) -> None:
        """
        Move a value downwards until the heap property is restored.

        Logic:
            - Compare the current value with its children.
            - Select the child that should come first.
            - Swap if that child should come before the current value.
            - Continue until no swap is needed.

        Time Complexity: O(log n)

        Space Complexity: O(1)
        """
        while True:
            left_index = self._left_child_index(index)
            right_index = self._right_child_index(index)
            selected_index = index

            if (
                left_index < len(self._heap)
                and self._comes_before(
                    self._heap[left_index],
                    self._heap[selected_index],
                )
            ):
                selected_index = left_index

            if (
                right_index < len(self._heap)
                and self._comes_before(
                    self._heap[right_index],
                    self._heap[selected_index],
                )
            ):
                selected_index = right_index

            if selected_index == index:
                break

            self._heap[index], self._heap[selected_index] = (
                self._heap[selected_index],
                self._heap[index],
            )

            index = selected_index

    def _comes_before(self, first: Any, second: Any) -> bool:
        """
        Return True if 'first' should appear above 'second'.

        Min Heap:
            Smaller values come first.

        Max Heap:
            Larger values come first.

        Time Complexity: O(1)
        """
        if self._heap_type == "min":
            return first < second

        return first > second

    @staticmethod
    def _parent_index(index: int) -> int:
        """Return the parent index."""
        return (index - 1) // 2

    @staticmethod
    def _left_child_index(index: int) -> int:
        """Return the left-child index."""
        return (2 * index) + 1

    @staticmethod
    def _right_child_index(index: int) -> int:
        """Return the right-child index."""
        return (2 * index) + 2

    def __str__(self) -> str:
        """Return the array representation of the heap."""
        return str(self._heap)
