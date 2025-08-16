from typing import Generic, TypeVar

T = TypeVar("T")

class Repository(Generic[T]):
    def __init__(self):
        self._items: list[T] = []

    def add(self, item: T) -> None:
        self._items.append(item)

    def get_all(self) -> list[T]:
        return self._items
    
    def update(self, item_id: int, new_item: T) -> bool:
        for index, item in enumerate(self._items):
            if item.id == item_id:
                self._items[index] = new_item
                return True
        return False


    def get_by_id(self, id: int) -> T | None:
        for item in self._items:
            if item.id == id:
                return item
        return None

    def delete(self, id: int) -> int | None:
    # find item first
        for item in self._items:
            if item.id == id:
                self._items = [i for i in self._items if i.id != id]
                return id   # return the deleted id
        return None   # if no match found

        
            
         
