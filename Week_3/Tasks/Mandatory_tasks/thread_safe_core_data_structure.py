import threading
from typing import Any, Optional


class ThreadSafeArray:
    def __init__(self, capacity):
        self.array = [None] * capacity
        self.size = 0
        self.lock = threading.Lock()
        self.capacity = capacity

    def insert(self, index, value):
        with self.lock:
            if index < 0 or index > self.size:
                raise IndexError("Index out of range")

            if self.size == self.capacity:
                raise IndexError("Array overflow")

            for i in range(self.size, index, -1):
                self.array[i] = self.array[i - 1]

            self.array[index] = value
            self.size += 1

    def append(self, value: Any) -> None:
        with self.lock:
            if self.size == self.capacity:
                raise IndexError("Array overflow")

            self.array[self.size] = value
            self.size += 1

    def search(self, value: Any) -> None:
        with self.lock:
            for i in range(self.size):
                if self.array[i] == value:
                    return self.array[i]
            return None

    def delete(self, value: Any) -> None:
        with self.lock:
            index = -1
            for i in range(self.size):
                if self.array[i] == value:
                    index = i
                    break

            if index == -1:
                return

            for i in range(index, self.size - 1):
                self.array[i] = self.array[i + 1]

            self.array[self.size - 1] = None
            self.size -= 1

    # def insert(self, index, value):
    #     with self.lock:
    #         if index > self.size:
    #             raise IndexError("Index out of range")
    #
    #         for i in range(self.size):
    #             if i == index:
    #                 self.array[i + 1] = self.array[i]
    #                 self.array[i] = value
    #                 self.size += 1

arr = ThreadSafeArray(8)
arr.append(10)
arr.append(20)
arr.append(30)
print('Result:', arr.search(30))
print(f"Delete: {arr.delete(30)}")


class ThreadSafeSinglyLinkedList:
    class Node:
        def __init__(self, value):
            self.value = value
            self.next = None

    def __init__(self):
        self.head = None
        self._lock = threading.Lock()

    def append(self, value: Any) -> None:
        with self._lock:
            new_node = self.Node(value)
            if not self.head:
                self.head = new_node
                return

            current = self.head
            while current.next is not None:
                current = current.next

            current.next = new_node
            return

    def search(self, value: Any) -> None:
        with self._lock:
            current = self.head
            while current is not None:
                if current.value == value:
                    return current.value
                current = current.next
            return None

    def delete(self, value) -> bool:
        with self._lock:
            if not self.head:
                return False

            if self.head.value == value:
                self.head = self.head.next
                return True

            current = self.head
            while current.next is not None:
                if current.next.value == value:
                    current.next = current.next.next
                    return True
                current = current.next
            return False


class ThreadSafeDoublyLinkedList:
    class Node:
        def __init__(self, value):
            self.value = value
            self.next = None
            self.prev = None

    def __init__(self):
        self.head = None
        self.tail = None
        self._lock = threading.Lock()

    def append(self, value: Any) -> None:
        with self._lock:
            new_node = self.Node(value)
            if not self.head:
                self.head = new_node
                self.tail = new_node

            current = self.head
            prev = None
            while current.next is not None:
                prev = current
                current = current.next

            current.next = new_node
            new_node.prev = current
            self.tail = new_node
            return

    def search(self, value: Any) -> bool:
        with self._lock:
            current = self.head
            while current is not None:
                if current.value == value:
                    return True
                current = current.next
            return False

    def delete(self, value: Any) -> bool:
        with self._lock:
            #Case 0
            if not self.head:
                return False

            #Delete head
            if self.head.value == value:
                self.head = self.head.next
                if self.head:
                    self.head.prev = None
                else:
                    self.tail = None
                return True

            #Delete tail
            if self.tail.value == value:
                self.tail = self.tail.prev
                self.tail.next = None
                return True

            #Delete element
            current = self.head
            while current.next is not None:
                if current.next.value == value:
                    current.next = current.next.next
                    if current.next:
                        current.next.prev = current
                    else:
                        self.tail = current
                    return True
                current = current.next
            return False


class ThreadSafeHashTable:
    DELETED = object()
    def __init__(self, capacity):
        self._lock = threading.Lock()
        self.capacity = capacity
        self.table = [None] * self.capacity
        self.n = 0
        self.delete_count = 0

    def _hash_function(self, key) -> sum:
        with self._lock:
            return sum(ord(str(char)) for char in key) % self.capacity

    def _resize(self) -> None:
        with self._lock:
            old_table = self.table
            self.capacity *= 2
            self.n = 0
            self.table = [None] * self.capacity
            for table in old_table:
                for key in table:
                    self.add(key)

    def _rebuild(self) -> None:
        with self._lock:
            old_table = self.table
            self.n = 0
            self.table = [None] * self.capacity
            self.delete_count = 0
            for table in old_table:
                for key in (None, self.DELETED):
                    self.add(key)
    
    def _load_factor(self):
        with self._lock:
            return self.n / self.capacity
    
    def add(self, key: Any) -> None:
        with self._lock:
            if self.n == self.capacity:
                self._resize()

            if self._load_factor() > 0.75:
                self._resize()

            index = self._hash_function(key)
            table = self.table[index]
            if key not in table:
                table[index] = key
                self.n += 1
            return

    def contain(self, key: Any) -> None:
        with self._lock:
            index = self._hash_function(key)
            if self.table[index] == key:
                return key
            index = (index + 1) % self.capacity
            return None

    def delete(self, key):
        with self._lock:
            index = self._hash_function(key)

            while self.table[index] is not None:
                if self.table[index] == key:
                    self.table[index] = self.DELETED
                    self.delete_count += 1
                    if self.delete_count > self.n:
                        self._rebuild()
                    return True
                index = (index + 1) % self.capacity

            return False


class ThreadSafeStack:
    def __init__(self, capacity=128):
        self.capacity = capacity
        self.stack = [None] * self.capacity
        self._n = 0
        self._lock = threading.Lock()

    def append(self, value: Any) -> bool:
        with self._lock:
            if self._n > self.capacity:
                return False

            self.stack[self._n] = value
            self._n += 1
            return True

    def pop(self) -> Optional[Any]:
        with self._lock:
            if self._n == 0:
                return None

            self._n -= 1
            deleted = self.stack[self._n]
            self.stack[self._n] = None
            return deleted

    def front_peek(self) -> Optional[Any]:
        with self._lock:
            if not self.stack:
                return None
            return self.stack[0]

    def rear_peek(self) -> None:
        with self._lock:
            if not self.stack:
                return None
            return self.stack[-1]

    def is_empty(self) -> bool:
        with self._lock:
            return self._n == 0

    def size(self) -> int:
        with self._lock:
            return len(self.stack)

class ThreadSafeQueue:
    def __init__(self, capacity=128):
        self.capacity = capacity
        self.queue = [None] * self.capacity
        self.quantity = 0
        self._lock = threading.Lock()

    def append(self, value: Any) -> Optional[Any]:
        with self._lock:
            if self.quantity >= self.capacity:
                raise IndexError("Queue overflow")

            self.queue[self.quantity] = value
            self.quantity += 1
            return True

    def left_pop(self) -> Optional[Any]:
        with self._lock:
            if not self.quantity:
                raise IndexError("Can't delete from empty queue")

            deleted = self.queue[0]
            for i in range(1, self.quantity):
                self.queue[i - 1] = self.queue[i]
            self.queue[self.quantity - 1] = None

            self.quantity -= 1
            return deleted

    def size(self):
        with self._lock:
            return self.quantity

    def front_peek(self) -> Optional[Any]:
        with self._lock:
            if self.quantity == 0:
                return None
            return self.queue[0]

    def rear_peek(self) -> Optional[Any]:
        with self._lock:
            if self.quantity == 0:
                return None
            return self.queue[self.quantity - 1]

    def is_empty(self) -> bool:
        with self._lock:
            return self.quantity == 0

    def is_full(self) -> bool:
        with self._lock:
            return self.quantity >= self.capacity