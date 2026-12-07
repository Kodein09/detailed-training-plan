import math
#
# class Set:
#     DELETED = object()
#
#     def __init__(self, capacity=8):
#         self.bucket = [[] for _ in range(capacity)]
#         self.capacity = capacity
#         self.size = 0
#
#     def _hash_function(self, key):
#         return sum(ord(char) for char in str(key)) % self.capacity
#
#     def _resize(self):
#         old_bucket = self.bucket
#         self.size = 0
#         self.capacity *= 2
#         for bucket in old_bucket:
#             for value in bucket:
#                 self.put(value)
#
#     def _load_factor(self):
#         return self.size / self.capacity
#
#     def put(self, value):
#         if self._load_factor() > 0.75:
#             self._resize()
#
#         index = self._hash_function(value)
#         bucket = self.bucket[index]
#         if value not in bucket:
#             bucket.append(value)
#             self.size += 1
#
#     def contains(self, value):
#         index = self._hash_function(value)
#         bucket = self.bucket[index]
#         if value in bucket:
#             return value
#         return None
#
#     def delete(self, value):
#         index = self._hash_function(value)
#         bucket = self.bucket[index]
#         if value in bucket:
#             bucket[value] = self.DELETED
#             self.size -= 1
#
# my_set = Set()
# my_set.put(10)
# my_set.put(20)
# my_set.put(20)

class BloomFilter:
    def __init__(self, bit_array_size, false_probability):
        self.size = self.get_size(bit_array_size, false_probability)
        self.fp = false_probability
        self.bit_array = [0] * self.size
        self.get_hash = self.get_hash_count(self.size, bit_array_size)

    def _hash_function(self, value):
        hash_value = 0
        for char in str(value):
            hash_value += char % self.size
        return hash_value

    def add(self, value):
        pass

    def check(self):
        pass

    @staticmethod
    def get_hash_count(n, p):
        m = (n * math.log(p))/(math.log(2)**2)
        return int(m)

    @staticmethod
    def get_size(m, n):
        k = (m * n) * math.log(2)
        return int(k)
