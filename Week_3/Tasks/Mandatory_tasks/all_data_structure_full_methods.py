# class DynamicArray:
#     def __init__(self, _capacity=8):
#         self._capacity = _capacity
#         self._n = 0
#         self._data = [None] * self._capacity
#
#     def __str__(self):
#         return str(self._data[:self._n])
#
#     def __getitem__(self, item):
#         if 0 <= item < self._n:
#             return self._data[item]
#         raise IndexError("Index out of range")
#
#     def __setitem__(self, key, value):
#         if 0 <= key < self._n:
#             self._data[key] = value
#         else:
#             raise IndexError("Index out of range")
#
#     def append(self, value):
#         if self._capacity == self._n:
#             self._resize(self._capacity * 2)
#
#         self._data[self._n] = value
#         self._n += 1
#
#     def insert(self, index, value):
#         if self._n == self._capacity:
#             self._resize(self._capacity * 2)
#
#         for i in range(self._n - 1, index, -1):
#             self._data[i + 1] = self._data[i]
#
#         self._data[index] = value
#         self._n += 1
#
#     def pop(self):
#         if self._n == 0:
#             return None
#
#         value = self._data[self._n - 1]
#         self._data[self._n - 1] = None
#         self._n -= 1
#
#         return value
#
#     def _resize(self, new_capacity):
#         new_data = [None] * new_capacity
#
#         for i in range(self._n):
#             new_data[i] = self._data[i]
#
#         self._data = new_data
#         self._capacity = new_capacity
#
#
#     def length(self):
#         return self._n


# class Stack:
#     def __init__(self):
#         self.stack = []
#         self._n = 0
#
#     def push(self, value):
#         if self._n == len(self.stack):
#             self.stack = self.stack + [None]
#         self.stack[self._n] = value
#         self._n += 1
#         return value
#
#     def pop(self):
#         if self.is_empty():
#             return None
#
#         value = self.stack[self._n - 1]
#         self.stack[self._n - 1] = None
#         self._n -= 1
#
#         return value
#
#     def peek(self):
#         if self.is_empty():
#             return None
#         return self.stack[-1]
#
#     def is_empty(self):
#         return self._n == 0
#
#     def size(self):
#         return self._n


# class Queue:
#     def __init__(self):
#         self.queue = [None] * 2
#         self.front = 0
#         self.rear = -1
#         self._n = 0
#         self.capacity = 2
#
#     def _resize(self):
#         new_capacity = self.capacity * 2
#         new_queue = [None] * new_capacity
#
#         for i in range(self._n):
#             new_queue[i] = self.queue[(self.front + 1) % self.capacity]
#
#         self.queue = new_queue
#         self.front = 0
#         self.rear = self._n - 1
#         self.capacity = new_capacity
#
#     def enqueue(self, value):
#         if self._n == self.capacity:
#             self._resize()
#
#         self.rear = (self.rear + 1) % self.capacity
#         self.queue[self.rear] = value
#         self._n += 1
#
#     def dequeue(self):
#         if self.is_empty():
#             return None
#
#         value = self.queue[self.front]
#         self.queue[self.front] = None
#         self.front = (self.front + 1) % self.capacity
#         self._n -= 1
#         return value
#
#     def peek(self):
#         if self.is_empty():
#             return None
#         return self.queue[0]
#
#     def rear(self):
#         if self.is_empty():
#             return None
#         return self.queue[-1]
#
#     def is_empty(self):
#         return self._n == 0
#
#     def size(self):
#         return self._n


# class LinkedList:
#     pass

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.bucket = [[] for _ in range(self.size)]
        self.count = 0

    def hash_function(self, value):
        return sum(ord(c) for c in value) % self.size

    def put(self, value):
        index = self.hash_function(value)
        bucket = self.bucket[index]

        for val in bucket:
            if val == value:
                return

        new_bucket = [None] * (len(bucket) + 1)
        for i in range(len(bucket)):
            new_bucket[i] = bucket[i]
        new_bucket[len(bucket)] = value
        self.bucket[index] = new_bucket
        self.count += 1

        if self.load_factor() > 0.75:
            self.rehash()

    def contains(self, value):
        index = self.hash_function(value)
        for v in self.bucket[index]:
            if v == value:
                return True
        return False

    def remove(self, value):
        index = self.hash_function(value)
        bucket = self.bucket[index]

        for i in range(len(bucket)):
            if bucket[i] == value:
                #Shifting to the left
                for j in range(i, len(bucket) - 1):
                    bucket[j] = bucket[j + 1]
                #pop
                new_bucket = [None] * (len(self.bucket - 1))
                for v in range(len(new_bucket)):
                    new_bucket[v] = bucket[v]
                self.bucket[index] = new_bucket
                self.count -= 1
                return True
        return False

    def rehash(self):
        old_bucket = self.bucket
        self.size *= 2
        self.bucket = [[] for _ in range(self.size)]
        self.count = 0
        for bucket in old_bucket:
            for value in bucket:
                self.put(value)

    def load_factor(self):
        return self.count / self.size

import unittest

class TestHastTable(unittest.TestCase):
    def setUp(self):
        self.hashtable = HashTable()

    def test_put(self):
        self.hashtable.put(10)
        self.assertEqual(self.hashtable.contains(10), True)

    def test_contains(self):
        self.hashtable.contains(9)
        check = self.hashtable.contains(9)
        self.assertEqual(check, True)

    def test_remove(self):
        self.hashtable.put(111)
        self.hashtable.contains(29)
        pop = self.hashtable.remove(29)
        self.assertEqual(pop, True)

    def test_rehash(self):
        pass
    def test_hash_function(self):
        pass
    def test_load_factor(self):
        pass

# abcd = ['A', 'B', 'C', 'D']
# value = 'B'
# for i in range(len(abcd)):
#     if abcd[i] == value:
#         for j in range(i, len(abcd) - 1):
#             abcd[j] = abcd[j + 1]
#             print(f"i: {abcd[i]}, j: {abcd[j]}")
#         abcd.pop()
# print(abcd)

# bucket = [1,2,3,4,5,3,3,6,7,3,8]
# value = 3
# i = 0
# while i < len(bucket):
#     if bucket[i] == value:
#         for j in range(i, len(bucket) - 1):
#             bucket[j] = bucket[j + 1]
#         bucket.pop()
#     else:
#         i += 1
# print(bucket)