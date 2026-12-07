#DynamicArray
class DynamicArray:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.data = [None] * self._capacity
        self._count = 0

    def __str__(self):
        return str(self.data[:self._count])

    def __iter__(self):
        dynamic_array_iter = iter(self.data[:self._count])
        return dynamic_array_iter

    def __getitem__(self, index):
        if not (0 <= index < self._count):
            raise IndexError("Index out of range")
        else:
            return self.data[index]

    def __setitem__(self, key, value):
        if not 0 <= key < self._count:
            raise IndexError("Index out of range")
        else:
            self.data[key] = value

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._count):
            new_data[i] = self.data[i]
        self.data = new_data
        self._capacity = new_capacity

    def append(self, value):
        if self._count == self._capacity:
            self._resize(self._capacity * 2)

        self.data[self._count] = value
        self._count += 1

    def pop(self):
        if self._count == 0:
            raise ValueError("Popped from empty list")

        value = self.data[self._count - 1]
        self.data[self._count - 1] = None
        self._count -= 1

        if self._count < self._capacity // 4:
            self._resize(self._capacity // 2)
        return value

    def insert(self, index, value):
        if not (0 <= index <= self._count):
            raise IndexError("Index out of range")

        if self._count == self._capacity:
            self._resize(self._capacity * 2)

        for i in range(self._count, index - 1, -1):
            self.data[i] = self.data[i - 1]

        self.data[index] = value
        self._count += 1

    def size(self):
        return self._count

#Stack
class Stack:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.stack = [None] * self._capacity
        self._count = 0

    def __iter__(self):
        stack_iter = reversed(self.stack[:self._count])
        return stack_iter

    def _resize(self, new_capacity):
        new_stack = [None] * new_capacity
        for i in range(self._count):
            new_stack[i] = self.stack[i]
        self.stack = new_stack
        self._capacity = new_capacity


    def push(self, value):
        if self._count == len(self.stack):
            new_stack = [None] * (self._capacity * 2)
            for i in range(self._count):
                new_stack[i] = self.stack[i]
            self.stack = new_stack
        self.stack[self._count] = value
        self._count += 1

    def pop(self):
        if self._count == 0:
            raise ValueError("Popped from empty stack")

        value = self.stack[self._count - 1]
        self.stack[self._count - 1] = None
        self._count -= 1

        if self._count < self._capacity // 4:
            self._resize(self._capacity // 2)

        return value

    def peek(self):
        if self._count == 0:
            raise ValueError("Peek from empty stack")
        return self.stack[self._count - 1]

    def is_empty(self):
        return self._count == 0

    def size(self):
        return self._count

class Queue:
    def __init__(self):
        self.queue = []
        self._count = 0

    def __iter__(self):
        queue_iter = iter(self.queue)
        return queue_iter

    def push_back(self, value):
        self.queue[self._count] = value
        self._count += 1

    def pop_front(self):
        if self._count == 0:
            raise ValueError("Popper from empty queue")

        value = self.queue[0]
        self.queue[0] = None
        self._count -= 1
        return value

    def front_peek(self):
        return self.queue[0]

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return self._count

class Set:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.bucket = [[] for _ in range(self._capacity)]
        self._count = 0

    def __iter__(self):
        set_iter = iter(self.bucket[:self._count])
        return set_iter

    def hash_function(self, value):
        return sum(ord(c) for c in value) % self._capacity

    def add(self, value):
        index = self.hash_function(value)
        if value in self.bucket[index]:
            return
        else:
            self.bucket[index] = value
            self._count += 1

    def pop(self):
        if len(self.bucket) == 0:
            raise ValueError("Popped from empty set")
        value = self.bucket[self._count - 1]
        self.bucket[self._count - 1] = None
        self._count -= 1
        return value

    def contains(self, value):
        index = self.hash_function(value)
        if value in self.bucket[index]:
            return index
        return None