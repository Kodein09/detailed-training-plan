# class PersistentArray:
#     def __init__(self, capacity=128):
#         self.capacity = capacity
#         self.array = [None] * capacity
#         self.quantity = 0
#         self.cons = []
#
#     def persistent(self, array):
#         self.cons = array.copy()
#         return self.cons
#
#     def append(self, value):
#         if self.quantity >= self.capacity:
#             raise IndexError("Array overflow")
#
#         self.persistent(self.array)
#         self.array[self.quantity] = value
#         self.quantity += 1
#         return
#
#     def insert(self, index, value):
#         if index <= self.quantity <= self.capacity:
#             self.persistent(self.array)
#             self.array[index] = value
#             self.quantity += 1
#
#         raise IndexError("Index out of range or array overflow")
#
#     def search(self, value):
#         if self.quantity == 0:
#             return None
#
#         for i in range(self.quantity):
#             if self.array[i] == value:
#                 return self.array[i]
#         return None
#
#     def delete(self, value):
#         if self.quantity == 0:
#             raise IndexError("Can't delete from empy array")
#
#         self.persistent(self.array)
#         index = 0
#         for i in range(self.quantity):
#             if self.array[i] == value:
#                 index = self.array[i]
#
#         for j in range(1, index):
#             self.array[j - 1] = self.array[j]
#
#         self.array[index] = None
#         self.quantity -= 1
#         return

class PersistentArray:
    def __init__(self):
        pass