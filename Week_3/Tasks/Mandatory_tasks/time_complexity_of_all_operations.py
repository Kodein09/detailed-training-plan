class DynamicArray:
    def __init__(self, _capacity=8):
        self._capacity = 8
        self.data = [None] * self._capacity
        self._count = 0

    def __str__(self):
        return str(self.data[:self._count])

    def __getitem__(self, index):
        if not (0 <= index < self._count):
            raise IndexError("Index out of range")
        else:
            return self.data[index]

    def __setitem__(self, key, value):
        if not (0 <= key <= self._count):
            raise IndexError("Index out of range")
        else:
            self.data[key] = value

    def __iter__(self):
        my_iter = iter(self.data[:self._count])
        return my_iter

    def _resize(self, new_capacity):    #O(n) but for append will be O(1)
        new_data = [None] * new_capacity
        for i in range(self._count):
            new_data[i] = self.data[i]
        self.data = new_data
        self._count += 1

    def append(self, value):    #O(1)
        if self._count == self._capacity:
            self._resize(self._capacity * 2)
        self.data[self._count] = value
        self._count += 1

    def pop(self):     #(1)
        value = self.data[self._count - 1]
        self.data[self._count - 1] = None
        self._count -= 1

        if self._count < self._capacity // 4:
            self._resize(self._capacity // 2)
        return value

    def insert(self, index, value):    #O(n)
        if not (0 <= index < self._count):
            raise IndexError()

        if self._count == self._capacity:
            self._resize(self._capacity * 2)

        for i in range(index - 1):
            self.data[i] = self.data[i - 1]

        self.data[index] = value
        self._count += 1

    def size(self):    #O(1)
        return self._count

class Stack:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.stack = [None] * _capacity
        self._n = 0    #Shows the number of elements

    def _resize(self, new_capacity):     #O(n)
        new_stack = [None] * new_capacity
        for i in range(self._n):
            new_stack[i] = self.stack[i]
        self.stack = new_stack
        self._capacity = new_capacity

    def push(self, value):    #O(1)
        if self._n == len(self.stack):
            new_stack = [None] * (2 * len(self.stack))
            for i in range(len(self.stack)):
                new_stack[i] = self.stack[i]
            self.stack = new_stack
        self.stack[self._n] = value
        self._n += 1

    def pop(self):    #O(1)
        if self._n == 0:
            return None

        value = self.stack[self._n - 1]
        self.stack[self._n - 1] = None
        self._n -= 1

        if self._n < self._capacity // 4:
            self._resize(self._capacity // 2)

        return value

    def peek(self):    #O(1)
        if self._n == 0:
            return None
        return self.stack[self._n - 1]

    def is_empty(self):    #O(1)
        return self._n == 0

    def size(self):    #O(1)
        return self._n

class Queue:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.queue = [None] * self._capacity
        self._n = 0

    def _resize(self, new_capacity):    #O(1)
        new_queue = [None] * new_capacity
        for i in range(self._n):
            new_queue[i] = self.queue[i]
        self.queue = new_queue
        self._capacity = new_capacity

    def enqueue(self, value):    #O(1)
        if self._n == len(self.queue):
            new_stack = [None] * (2 * len(self.queue))
            for i in range(len(self.queue)):
                new_stack[i] = self.queue[i]
            self.queue = new_stack
        self.queue[self._n] = value
        self._n += 1

    def dequeue(self):    #Without collections.deque which give us dequeue in O(1), the Asymptotic Time Complexity will be O(n)
        if self._n == 0:
            return None

        value = self.queue[0]
        for i in range(1, self._n):
            self.queue[i - 1] = self.queue[i]
        self.queue[self._n - 1] = None
        self._n -= 1

        if self._n < self._capacity // 4:
            self._resize(self._capacity // 2)

        return value

    def front(self):    #O(1)
        if self._n == 0:
            raise ValueError("Peek from empty queue")
        return self.queue[0]

    def rear(self):    #O(1)
        if self._n == 0:
            raise ValueError("Peek from empty queue")
        return self.queue[self._n - 1]

    def is_empty(self):    #O(1)
        return self._n == 0


class HashTable:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.bucket = [[] for _ in range(self._capacity)]
        self.count = 0

    def hash_function(self, value):
        return sum(ord(c) for c in value) % self._capacity

    def rehash(self):    #O(n)
        old_bucket = self.bucket
        self._capacity *= 2
        self.count = 0
        self.bucket = [[] for _ in range(self._capacity)]
        for bucket in old_bucket:
            for value in bucket:
                self.add(value)

    def add(self, value):    #Amortized: O(1) Worst case: O(n)
        if self._capacity == len(self.bucket):
            self.rehash()

        index = self.hash_function(value)
        bucket = self.bucket[index]

        new_bucket = [None] * (len(bucket) + 1)
        for i in range(len(bucket)):
            new_bucket[i] = bucket[i]
        self.bucket[index] = new_bucket
        self.count += 1

        if self.load_factor() > 0.75:
            self.rehash()

    def contains(self, value):    #O(1) Worst case: O(n) if all stored in one chain
        if len(self.bucket) == 0:
            return None

        index = self.hash_function(value)
        for val in self.bucket[index]:
            if val == value:
                return value
        return None

    def remove(self, index, value):    #Averagee: O(1) Worst case: O(n)
        index = self.hash_function(value)
        bucket = self.bucket[index]

        pos = -1
        for i in range(len(bucket)):
            if bucket[i] == value:
                pos = i
                break

        if pos == -1:
            return None

        new_bucket = [None] * (len(bucket) - 1)
        j = 0
        for i in range(len(bucket)):
            if i != pos:
                new_bucket[j] = bucket[i]
                j += 1

        self.bucket[index] = new_bucket
        self.count -= 1
        return value

    def load_factor(self):
        return self.count / self._capacity


class Sets:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.bucket = [[] for _ in range(self._capacity)]
        self._count = 0

    def hash_function(self, value):
        return sum(ord(c) for c in value) % self._capacity

    def add(self, value):    #Average: O(1) Worst: O(n)
        index = self.hash_function(value)
        bucket = self.bucket[index]
        if value in bucket:
            return
        else:
            bucket.append(value)
            self._count += 1

    def contains(self, value):    #Average: O(1) Worst: O(n)
        index = self.hash_function(value)
        return value in self.bucket[index]

    def remove(self, value):    #Average: O(1) Worst: O(n)
        index = self.hash_function(value)
        bucket = self.bucket[index]
        if value in bucket:
            bucket.pop(index)
            self._count -= 1

# class CircularQueue:
#     def __init__(self, capacity=1):
#         self.queue = [None] * capacity
#         self.capacity = capacity
#         self.size = 0
#         self.front = 0
#         self.rear = -1
#
#     def enqueue(self, value):
#         if self.size == self.capacity:
#             return None
#
#         self.queue[self.rear] = value
#         self.rear = (self.rear + 1) % self.capacity
#         self.size += 1
#         return value
#
#     def dequeue(self):
#         if self.size == self.capacity:
#             return None
#
#         value = self.queue[self.front]
#         self.queue[self.front] = None
#         self.front = (self.front + 1) % self.capacity
#         self.size -= 1
#         return value
#
#     def get_front(self):
#         return None if self.size == 0 else self.queue[self.front]
#
#     def get_rear(self):
#         return None if self.size == 0 else self.queue[(self.rear - 1 + self.capacity) % self.capacity]
#
#     def is_empty(self):
#         return self.size == 0


# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#
#     def traverse_and_print(head):
#         current_node = head
#         while current_node:
#             print(current_node.data, end='->')
#             current_node = current_node.next
#         return 'null'
#
#     def find_lowest_value(head):
#         current_node = head
#         min_value = head.data
#         while current_node:
#             if current_node.data < min_value:
#                 min_value = current_node
#             current_node = current_node.next
#         return min_value
#
#     def delete_specific_node(head, node_to_delete):
#         if head == node_to_delete:
#             return head.next
#
#         current_node = head
#         while current_node.next and current_node.next != node_to_delete:
#             current_node = current_node.next
#
#         if current_node.next is None:
#             return head
#
#         current_node.next = current_node.next.next
#
#         return head