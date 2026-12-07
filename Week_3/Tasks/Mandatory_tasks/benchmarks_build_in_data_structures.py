import timeit

class DynamicArray:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.array = [None] * self._capacity
        self._count = 0

    def _resize(self, new_capacity):
        new_array = [None] * new_capacity
        for i in range(self._count):
            new_array[i] = self.array[i]
        self.array = new_array
        self._capacity = new_capacity

    def append(self, value):
        if self._count == self._capacity:
            self._resize(self._capacity * 2)

        self.array[self._count] = value
        self._count += 1

    def pop(self):
        if self._count == 0:
            raise ValueError("Empty array")

        value = self.array[self._count - 1]
        self.array[self._count - 1] = None
        self._count -= 1

        if self._count < self._capacity // 4:
            self._resize(self._capacity // 2)

        return value

def test_dynamic_array():
    dynamic_array = DynamicArray()
    for i in range(10000):
        dynamic_array.append(i)

    for j in range(10000):
        dynamic_array.pop()

def test_builtin_list():
    my_list = []
    for i in range(10000):
        my_list.append(i)

    for j in range(10000):
        my_list.pop()

print(f"Dynamic Array: {timeit.timeit(test_dynamic_array, number=100)}")
print(f"Built-in python list: {timeit.timeit(test_builtin_list, number=100)}")


class Stack:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.stack = [None] * self._capacity
        self._count = 0

    def _resize(self, new_capacity):
        new_stack = [None] * new_capacity
        for i in range(len(self.stack)):
            new_stack[i] = self.stack[i]
        self.stack = new_stack
        self._capacity = new_capacity

    def push(self, value):
        if self._count == self._capacity:
            self._resize(self._capacity * 2)
        self.stack[self._count] = value
        self._count += 1

    def pop(self):
        if self._count == 0:
            raise ValueError("Error popping from empty stack")
        value = self.stack[self._count - 1]
        self.stack[self._count - 1] = None
        self._count -= 1
        return value

    def peek_rear(self):
        return self.stack[self._count - 1]

    def is_empty(self):
        return self.stack == 0

    def size(self):
        return self._count

def test_stack():
    stack = Stack()
    for i in range(1000):
        stack.push(i)

print(f"My own Stack: {timeit.timeit(test_stack, number=100)}")


class Queue:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.queue = [None] * self._capacity
        self._count = 0

    def enqueue(self, value):
        self.queue[self._count] = value
        self._count += 1

    def dequeue(self):
        value = self.queue[0]
        self.queue[0] = None
        self._count -= 1
        return value

    def front(self):
        return self.queue[0]

    def rear(self):
        return self.queue[self._count - 1]

    def is_empty(self):
        return self._count == 0

    def size(self):
        return self._count


class HashTable:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.bucket = [[] for _ in range(self._capacity)]
        self._count = 0

    def hash_function(self, value):
        return sum(ord(c) for c in value) % self._capacity

    def load_factor(self):
        return self._count / self._capacity

    def _resize(self, new_capacity):
        new_bucket = [[] for _ in range(new_capacity)]
        for i in self.bucket:
            new_bucket[i] = self.bucket[i]
        self.bucket = new_bucket
        self._capacity = new_capacity


    def _rehash(self):
        old_bucket = self.bucket
        self._capacity *= 2
        self._count = 0
        self.bucket = [[] for _ in range(self._capacity)]
        for bucket in old_bucket:
            for value in bucket:
                self.add(value)

    def add(self, value):
        index = self.hash_function(value)
        if value in self.bucket:
            return
        else:
            self.bucket[index] = value
            self._count += 1

        if self.load_factor() > 0.75:
            self._rehash()

    def delete(self, value):
        index = self.hash_function(value)
        bucket = self.bucket[index]



    def contains(self, value):
        index = self.hash_function(value)
        bucket = self.bucket[index]
        for i in range(len(bucket)):
            if value == bucket[i]:
                return value
        return None