from typing import Any


class Stack:
    """
    An array-backed stack that follows Last In, First Out (LIFO).

    Logic:
        - '_stack" is the underlying array used to store the elemenets.
        - '_top_index' stores the position where the next element will be added.
        - '_top_index' also represents the current number of elements.
        - The current top element is stored at '_top_index - 1'.
    
    Methods:
        Push:
            Add the element at '_top_index', then increase '_top_index'.
        
        Pop:
            Read the element at '_top_index -1', clear that position,
            then decrease '_top_index'.
        
        _Resize:
            When the underlying array becomes full, create a new array
            with double the capacity and copy the exisiting elements into it.
        
        Peek:
            View the top element of the stack

        Size:
            Return the length of the stack
    """
    def __init__(self, size = 1000):
        self._stack = [None] * size
        self._top_index = 0

    def is_empty(self) -> bool:
        """
        Return False of the stack contains elements
        Time Complexity: O(1)
        """
        return self._top_index == 0
    
    def pop(self) -> Any | bool:
        """
        Remove the last added element
        Time Complexity: O(1)
        """

        if self.is_empty():
            return None
        
        item = self._stack[self._top_index - 1]
        self._stack[self._top_index - 1] = None
        self._top_index -= 1

        return item 
    
    def push(self, element: Any) -> None:
        """
        Add an element to the next available space, resizes automatically
        Time Complexity: O(1) Amortized (Sometimes a resize is needed which is O(n).)
        """

        if self._top_index == len(self._stack):
            self._resize_up()
        self._stack[self._top_index] = element
        self._top_index += 1

    def _resize_up(self) -> None:
        """
        Used to automatically resize the stack if the stak is full.
        Time Complexity: O(1)
        """

        new_stack = [None] * (2 * len(self._stack))

        for i in range(self._top_index):
            new_stack[i] = self._stack[i]
        self._stack = new_stack

    def peek(self) -> Any | None:
        """
        Return the top element without removing it.
        Time Complexity: O(1)
        """

        if self.is_empty():
            return None
        
        return self._stack[self._top_index - 1]

    def size(self) -> int:
        """
        Return the number of elements in the stack.
        Time Complexity: O(1)
        """

        return self._top_index


