#Dynamic Array
class DynamicArray:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self._n = 0
        self._data = [None] * self._capacity

    def __str__(self):
        print(f"Return array in string by str via print: {str(self._data[:self._n])}")
        return str(self._data[:self._n])

    def __getitem__(self, index):
        if 0 <= index < self._n:
            print(f"Get item from the array with getitem:")
            return self._data[index]
        print(f"And if index is negative: raise IndexError")
        raise IndexError("Index out of range")

    def __setitem__(self, key, value):
        print(f"If index in array")
        if 0 <= key < self._n:
            print(f"Set value at index in array:")
            self._data[key] = value
            print(f"Array now: {self._data[:self._n]}, size={self._n}, capacity={self._capacity}")
        else:
            print(f"In else case index out of range:")
            raise IndexError("Index out of range")

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        print(f"Resize array from {self._capacity} to {new_capacity}")
        for i in range(self._n):
            print(f"Copy index i: {i} in data: {self._data[i]} -> new_data[{i}]")
            new_data[i] = self._data[i]
        print(f"New data: {new_data}")
        self._data = new_data
        print(f"And put variable new data in self._data: {self._data}")
        print(f"Old capacity: {self._capacity}")
        self._capacity = new_capacity
        print(f"And new capacity: {self._capacity}")
        print(f"Array now: {self._data[:self._n]}, size={self._n}, capacity={self._capacity}")

    def append(self, index, value):
        if not (0 <= index < self._n):
            print("Call IndexError if index is negative:")
            raise IndexError("Index out of range")

        if self._n == self._capacity:
            self._resize(self._capacity * 2)
            print(f"Check if elements equal capacity and if it is call resize: {self._capacity} -> {self._capacity * 2}")

        self._data[self._n] = value
        print(f"Append value in the end of the array: {self._data[self._n]}")
        self._n += 1
        print(f"Increase by 1 length of the array: {self._n}")
        print(f"Array now: {self._data[:self._n]}, size={self._n}, capacity={self._capacity}")

    def insert(self, index, value):
        if self._n == self._capacity:
            print(f"Check if elements quantities equal capacity")
            self._resize(self._capacity * 2)
            print(f"And if so multiply capacity: {self._capacity} -> {self._capacity * 2}")

        for i in range(self._n - 1, index - 1, -1):
            print(f"Go through array from {self._n} to {index - 1} in reverse order")
            print(f"Every iteration {i + 1} will be equal {i}")
            self._data[i + 1] = self._data[i]

        print(f"Insert value {value} at index: {index}")
        self._data[index] = value
        print(f"Increase number of elements {self._n} -> {self._n + 1}")
        self._n += 1
        print(f"Array now: {self._data[:self._n]}, size={self._n}, capacity={self._capacity}")

    def pop(self):
        if self._n == 0:
            print(f"If array is empty raise IndexError:")
            raise IndexError("Pop from empty array")

        value = self._data[self._n - 1]
        print(f"Stored popped element in value: {value}")
        self._data[self._n - 1] = None
        print(f"Clear last element of the array: {self._data[self._n - 1]}")
        self._n -= 1
        print(f"And decrease length of the array: {self._n}")

        if 0 < self._n < self._capacity // 4:
            self._resize(self._capacity // 2)
            print(f"If capacity too big for low element - divide it by self._capacity // 2: {self._capacity // 2}")
        print(f"Return the value: {value}")
        print(f"Array now: {self._data[:self._n]}, size={self._n}, capacity={self._capacity}")
        return value

    def size(self):
        print(f"Size of the array: {self._n}")
        return self._n

#Linked List
class LinkedList:
    class Node:
        def __init__(self, value):
            self.value = value
            self.next = None

    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def insert(self, index, value):
        if index < 0 or index > self.length:
            print(f"Raised Error if index was out of range:")
            raise IndexError("Index out of range")

        new_node = self.Node(value)
        print(f"New node: {new_node}")
        if index == 0:
            print(f"Linked new node:{new_node.next} to head: {self.head}")
            new_node.next = self.head
            self.head = new_node
            print(f"Pointer from new node to head: {self.head}")
            if self.length == 0:
                print(f"Length {self.length} equal 0")
                self.tail = new_node
                print(f"Then point from new node {new_node} to {self.tail}")
        elif index == self.length:
            print(f"Insert at the end for O(1)")
            self.tail.next = new_node
            print(f"Tail node {self.tail.next} link to new node: {new_node}")
            self.tail = new_node
            print(f"And point at tail: {self.tail}")
        else:
            current_node = self.head
            print(f"Current head node: {self.head}")
            for _ in range(index - 1):
                print(f"Iteration through linked list to the index: {index - 1}")
                current_node = current_node.next
                print(f"Every current node will be noded to next node: {current_node} and next: {current_node.next}")
            new_node.next = current_node.next
            print(f"Noded new node: {new_node.next} to next current node: {current_node.next}")
            current_node.next = new_node
            print(f"current node next {current_node.next} will be noded to new node: {new_node}")
        self.length += 1
        print(f"After adding node increase length: {self.length + 1}")

    def delete_front(self):
        if self.length == 0:
            print(f"If length equal zero raised IndexError")
            raise IndexError("Cannot delete from empty linked list")
        elif self.length == 1:
            print(f"If length equal one")
            self.head = None
            print(f"Head will be None: {self.head}")
            self.tail = None
            print(f"Tail also be None: {self.tail}")
        else:
            self.head = self.head.next
            print(f"Head equal next node: {self.head.next}")
        self.length -= 1
        print(f"Decrease length: {self.length - 1}")

    def delete_back(self):
        if self.length == 0:
            print(f"Length == zero raised IndexError")
            raise IndexError("Cannot delete from empty linked list")
        elif self.length == 1:
            print(f"Length == 1")
            self.head = None
            print(f"Head is None: {self.head}")
            self.tail = None
            print(f"Tail is None: {self.tail}")
        else:
            current_node = self.head
            print(f"Current node == {self.head}")
            while current_node.next != self.tail:

                current_node = current_node.next
            current_node.next = None
            self.tail = current_node
        self.length -= 1

    def search(self, value):
        if self.length == 0:
            return None
        elif self.length == 1:
            return self.head
        else:
            current_node = self.head
            while current_node:
                if current_node.data == value:
                    return current_node
                current_node = current_node.next
        return None

    def reverse(self):
        current = self.head
        prev = None
        while current:
            temporary = current.next
            current.next = prev
            prev = current
            current = temporary

#Stack
class Stack:
    def __init__(self):
        self.stack = []
        self.length = 0

    def push(self, value):
        if self.length < len(self.stack):
            self.stack[self.length] = value
        else:
            self.stack += [None] * (self.length * 2)
            self.stack[self.length] = value
        self.length += 1

    def pop(self):
        if self.length == 0:
            raise ValueError("Empty stack")

        top_index = self.length - 1
        value = self.stack[top_index]
        self.stack[top_index] = None
        self.length -= 1
        print(f"Popped element: {value}, new stack length: {self.length}")
        return value

    def peek_back(self):
        if self.length == 0:
            print(f"Length == {len(self.stack)}")
            raise ValueError("Empty stack")
        print(f"Peek last element: {self.stack[self.length - 1]}")
        return self.stack[self.length - 1]

    def is_empty(self):
        print(f"Check if stack {self.stack} is empty {len(self.stack)}")
        return self.length == 0

    def size(self):
        print(f"Check size of stack: {len(self.stack)}")
        return self.length

#Queue
class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, value):
        print(f"Enqueue value: {value}")
        return self.queue.append(value)

    def dequeue(self):
        if len(self.queue) == 0:
            print(f"Length == {len(self.queue)} raised IndexError")
            raise IndexError("Queue is empty")
        elif len(self.queue) == 1:
            print(f"Length == {len(self.queue)}")
            print(f"Dequeue element {self.queue} and return {None}")
            return None
        else:
            value = self.queue.pop(0)
            print(f"Popped element {value} from queue {self.queue}")
            return value

    def peek_front(self):
        print(f"Peek front side: {self.queue[0]}")
        return self.queue[0]

    def peek_rear(self):
        print(f"Peek rear side: {self.queue[-1]}")
        return self.queue[-1]

    def is_empty(self):
        print(f"Check if empty queue: {len(self.queue)} == 0")
        return len(self.queue) == 0

    def size(self):
        print(f"Size of queue: {len(self.queue)}")
        return len(self.queue)

class ChainedHashTable:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.bucket = [[] for _ in range(self._capacity)]
        self._count = 0

    def hash_function(self, value):
        return sum(ord(c) for c in value) % self._capacity

    def rehash(self):
        print(f"Rehash")
        old_bucket = self.bucket
        print(f"Create old_bucket {old_bucket} which contain bucket: {self.bucket}")
        self._capacity *= 2
        print(f"Double capacity: old={self._capacity}, new={self._capacity * 2}")
        self._count = 0
        print(f"Reset counter: {self._count}")
        self.bucket = [[] for _ in range(self._capacity)]
        print(f"Recreate new bucket/segment for hash-table with chain method: {self.bucket}")
        for bucket in old_bucket:
            print(f"For each bucket\segment: {bucket} in hash-table: {old_bucket}")
            for value in bucket:
                print(f"For each value: {value} in bucket/segment: {bucket}")
                self.add(value)
                print(f"Add rehashing value: {value} via add method")

    def load_factor(self):
        print(f"Load factor: count / capacity = {self._count / self._capacity}")
        return self._count / self._capacity

    def add(self, value):
        index = self.hash_function(value)
        print(f"Find hash of value: {index}")
        append = self.bucket[index].append(value)
        print(f"Add value: {value} in hash-table: {append}")
        self._count += 1
        print(f"Increase length: {self._count + 1}")

    def search(self, value):
        index = self.hash_function(value)
        print(f"Find hash of value: {index}")
        bucket = self.bucket[index]
        print(f"Stored position of index at bucket: {bucket}")
        for val in bucket:
            if val == value:
                return value
        return None

    def delete(self, value):
        index = self.hash_function(value)
        print(f"Find hash of value: {index}")
        bucket = self.bucket[index]
        print(f"Find list: {bucket}")
        for i, element in enumerate(bucket):
            print(f"For ")
            if element == value:
                print(f"If element: {element} == value: {value}")
                deleted = bucket.pop(i)
                print(f"Delete element: {deleted}")
                self._count -= 1
                print(f"Decrease length: {self._count - 1}")
                return element
        return None

class Sets:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.bucket = [[] for _ in range(self._capacity)]
        self._count = 0

    def hash_function(self, value):
        return sum(ord(c) for c in value) % self._capacity

    def add(self, value):
        index = self.hash_function(value)
        bucket = self.bucket[index]
        if value in bucket:
            return
        else:
            bucket.append(value)
            self._count += 1
        print(f"Add {value} in hash-table: {self.bucket}")

    def contains(self, value):
        index = self.hash_function(value)
        print(f"Find value of index: {index}")
        print(f"Return value: {value} if contains in {self.bucket} at index: {index}")
        return value in self.bucket[index]

    def remove(self, value):
        index = self.hash_function(value)
        bucket = self.bucket[index]
        if value in bucket:
            bucket.pop(value)
            self._count -= 1
        print(f"Popped element: {value} in hash-table: {self.bucket}")