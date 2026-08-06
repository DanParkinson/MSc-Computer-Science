from __future__ import annotations

from typing import Any, Literal

from data_structures.heaps.heaps import BinaryHeap


class PriorityQueue:
    """
    A priority queue implemented using a binary heap.

    Logic:
        - The priority queue delegates all storage and ordering
          to an internal BinaryHeap.
        - A max heap removes the highest priority first.
        - A min heap removes the lowest priority first.

    Methods:
        Enqueue:
            Insert a value into the priority queue.

        Dequeue:
            Remove and return the highest (or lowest) priority value.

        Peek:
            Return the next value without removing it.

        Is Empty:
            Return True when the queue contains no values.

        Size:
            Return the number of values in the queue.
    """

    def __init__(self, queue_type: Literal["min", "max"] = "max" ) -> None:
        """
        Create an empty priority queue.

        Requirements:
            - 'queue_type' must be either 'min' or 'max'.
        """
        self._heap = BinaryHeap(queue_type)

    def enqueue(self, value: Any) -> None:
        """
        Insert a value into the priority queue.

        Logic:
            - Delegate insertion to the binary heap.

        Time Complexity:
            O(log n)
        """
        self._heap.insert(value)

    def dequeue(self) -> Any:
        """
        Remove and return the next priority value.

        Logic:
            - Delegate removal to the binary heap.

        Returns:
            The highest priority value for a max queue.
            The lowest priority value for a min queue.

        Time Complexity:
            O(log n)
        """
        return self._heap.remove_root()

    def peek(self) -> Any:
        """
        Return the next priority value without removing it.

        Time Complexity:
            O(1)
        """
        return self._heap.peek()

    def is_empty(self) -> bool:
        """
        Return True if the queue contains no values.

        Time Complexity:
            O(1)
        """
        return self._heap.is_empty()

    def size(self) -> int:
        """
        Return the number of values stored in the queue.

        Time Complexity:
            O(1)
        """
        return self._heap.size()

    def __str__(self) -> str:
        """Return the underlying heap."""
        return str(self._heap)
