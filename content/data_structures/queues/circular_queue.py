from typing import Any

class CircularQueue:
    """
    An array-backed circular queue that follows First In, First Out (FIFO).

    Logic:
        - '_queue' is the underlying array used to store the elements.
        - '_front' stores the position of the next element to be removed.
        - '_rear' stores the position where the next element will be added.
        - '_size' stores the current number of elements in the queue.
        - Unlike a linear queue, '_front' and '_rear' wrap around to the
        beginning of the array when they reach the end, allowing empty
        space to be reused.

    Methods:
        Enqueue:
            Add the element at '_rear', wrap '_rear' to the beginning
            if necessary, then increase '_size'.

        Dequeue:
            Read the element at '_front', clear that position,
            wrap '_front' to the beginning if necessary,
            then decrease '_size'.

        _Resize:
            When the underlying array becomes full, create a new array
            with double the capacity. Copy the elements in FIFO order,
            then reset '_front' to 0 and '_rear' to '_size'.

        Peek:
            View the element at the front of the queue without removing it.

        Size:
            Return the number of elements currently in the queue.

        Is Empty:
            Return True when '_size' is 0.

        Is Full:
            Return True when '_size' equals the queue capacity.
    """
    def __init__(self, size: int = 1000):
        self._queue = [None] * size
        self._front = 0
        self._rear = 0
        self._size = 0

    def enqueue(self, element: Any) -> None:
        """
        If queue is full size up
        element is placed using modulo to go back to the start

        e.g.
        queue length of 5 and rear at 4 
        (4 + 1) % 5 = 0 <- start of the array

        Time Complexity: O(1) Amortized (Sometimes a resize is needed which is O(n).)
        """
        
        if self.is_full():
            self._resize_up()

        self._queue[self._rear] = element
        self._rear = (self._rear + 1) % len(self._queue) # This makes it circular
        self._size += 1

    def dequeue(self) -> Any | None:
        """
        Remove and return the element at the front of the queue.
        Time Complexity: O(1)
        """
        if self.is_empty():
            return None

        item = self._queue[self._front]
        self._queue[self._front] = None
        self._front = (self._front + 1) % len(self._queue)
        self._size -= 1

        return item

    def peek(self) -> Any | None:
        """
        Return the element at the front of the queue without removing it
        Time Complexity: O(1)
        """
        if self.is_empty():
            return None
        
        return self._queue[self._front]

    def is_empty(self) -> bool:
        """
        Return True if the queue contains no elements.
        Time Complexity: O(1)
        """
        return self._size == 0

    def size(self) -> int:
        """
        Return the number of elements in the queue.
        Time Complexity: O(1)
        """
        return self._size

    def _resize_up(self) -> None:
        """
        Double the queues capacity and copy the elements in FIFO order.

        After resizing:
         - The front element is moved to index 0.
         - '_front' is rest to 0.
         - '_rear' is set to the next available position.

        Time Complexity: O(n)
        """
        old_capcity = len(self._queue)
        new_queue = [None] * (2 * old_capcity)

        for i in range(self._size):
            source_index = (self._front + i) % old_capcity
            new_queue[i] = self._queue[source_index]

        self._queue = new_queue
        self._front = 0
        self._rear = self._size

    def is_full(self):
        """
        Return True is the queue is full.
        Time COmplexity: O(1)
        """
        return self._size == len(self._queue)

