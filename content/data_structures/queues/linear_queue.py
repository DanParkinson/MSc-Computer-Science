from typing import Any

class LinearQueue:
    """
    An array-backed queue that follows First In, First Out (FIFO).

    Logic:
        - '_queue' is the underlying array used to store the elements.
        - '_front' stores the position of the next element to be removed.
        - '_rear' stores the position where the next element will be added.
        - The number of elements in the queue is '_rear - _front'.

    Methods:
        Enqueue:
            Add the element at '_rear', then increase '_rear'.

        Dequeue:
            Read the element at '_front', clear that position,
            then increase '_front'.

        _Resize:
            When the underlying array becomes full, create a new array
            with double the capacity and copy the existing elements into it.

        Peek:
            View the element at the front of the queue without removing it.

        Size:
            Return the number of elements currently in the queue.
    """
    def __init__(self, size = 1000):
        self.queue = [None] * size
        self._front = 0
        self._rear = 0

    def is_empty(self) -> bool:
        """
        Return True if the queue contains no elements.
        Time Complexity O(1).
        """
        return self._front == self._rear

    def enqueue(self, element: Any) -> None:
        """
        Same as 'Push()'
        Add an element to the back of the queue.
        Automatically resize if rear reaches end of queue size.
        Time Complexity: O(1) Amortized (Sometimes a resize is needed which is O(n).)
        """
        if self._rear == len(self._queue):
            self._resize_up()

        self._queue[self._rear] = element
        self._rear += 1

    def dequeue(self) -> Any | None:
        """
        Same as 'Pop()'
        Remove the element at the front of the queue.
        Time Complexity: O(1)
        """

        if self.is_empty():
            return None

        item = self._queue[self._front]
        self._queue[self._front] = None
        self._front += 1

        return item


    def peek(self) -> Any | None:
        """
        Return the element at the front of the queue without removing it
        Time Complexity: O(1)
        """
        if self.is_empty():
            return None

        return self._queue[self._front]

    def size(self) -> int:
        """
        Return the size of the queue
        """
        return self._rear - self._front

    def _resize_up(self) -> None:
        """
        Automatically resizes the queue if queue full.
        Time Complexity: O(n)
        """

        new_queue = [None] * (2 * len(self._queue))

        for i in range(len(self._rear)):
            new_queue[i] = self._queue[i]
        self._queue = new_queue
