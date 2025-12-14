from typing import Any, Optional, List


class Stack:
    """Stack implementation with LIFO (Last In, First Out) behavior"""
    
    def __init__(self):
        self._items: List[Any] = []
    
    def push(self, item: Any) -> None:
        """Add an item to the top of the stack"""
        self._items.append(item)
    
    def pop(self) -> Optional[Any]:
        """Remove and return the top item from the stack"""
        if self.is_empty():
            return None
        return self._items.pop()
    
    def peek(self) -> Optional[Any]:
        """Return the top item without removing it"""
        if self.is_empty():
            return None
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """Check if the stack is empty"""
        return len(self._items) == 0
    
    def size(self) -> int:
        """Return the number of items in the stack"""
        return len(self._items)
    
    def clear(self) -> None:
        """Remove all items from the stack"""
        self._items.clear()
    
    def get_items(self) -> List[Any]:
        """Return a copy of all items (bottom to top)"""
        return self._items.copy()
