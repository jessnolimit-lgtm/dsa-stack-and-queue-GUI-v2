from typing import Any, Optional, List


class Queue:
    """Queue implementation with FIFO (First In, First Out) behavior"""
    
    def __init__(self):
        self._items: List[Any] = []
    
    def enqueue(self, item: Any) -> None:
        """Add an item to the rear of the queue"""
        self._items.append(item)
    
    def dequeue(self) -> Optional[Any]:
        """Remove and return the front item from the queue"""
        if self.is_empty():
            return None
        return self._items.pop(0)
    
    def peek(self) -> Optional[Any]:
        """Return the front item without removing it"""
        if self.is_empty():
            return None
        return self._items[0]
    
    def is_empty(self) -> bool:
        """Check if the queue is empty"""
        return len(self._items) == 0
    
    def size(self) -> int:
        """Return the number of items in the queue"""
        return len(self._items)
    
    def clear(self) -> None:
        """Remove all items from the queue"""
        self._items.clear()
    
    def get_items(self) -> List[Any]:
        """Return a copy of all items (front to rear)"""
        return self._items.copy()