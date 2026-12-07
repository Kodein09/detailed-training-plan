import random
import time
import unittest
import tracemalloc

# def bubble_sort(arr):
#     for i in range(0, len(arr) - 1):
#         swaped = False
#         for j in range(0, len(arr) - i - 1):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 swaped = True
#         if not swaped:
#             break
#     return arr
# print(bubble_sort([9,7,3,1,6,2,5,4,8]))

# def selection_sort(arr):
#     for i in range(0, len(arr)):
#         min_index = i
#         for j in range(i, len(arr)):
#             if arr[j] < arr[min_index]:
#                 min_index = j
#         arr[i], arr[min_index] = arr[min_index], arr[i]
#     return arr
# print(selection_sort([random.randint(0, 100) for _ in range(50)]))

# def insertion_sort(arr):
#     for i in range(1, len(arr)):
#         j = i
#         while arr[j - 1] > arr[j] and j > 0:
#             arr[j - 1], arr[j] = arr[j], arr[j - 1]
#             j -= 1
#     return arr
# print(insertion_sort([7,5,2,4,7,8,5,1,3,2,0]))

# def merge_sort(arr):
#     if len(arr) > 1:
#         left_arr = arr[:len(arr) // 2]
#         right_arr = arr[len(arr) // 2:]
#
#         merge_sort(left_arr)
#         merge_sort(right_arr)
#
#         i = 0
#         j = 0
#         k = 0
#
#         while i < len(left_arr) and j < len(right_arr):
#             if left_arr[i] < right_arr[j]:
#                 arr[k] = left_arr[i]
#                 i += 1
#             else:
#                 arr[k] = right_arr[j]
#                 j += 1
#             k += 1
#
#         while i < len(left_arr):
#             arr[k] = left_arr[i]
#             i += 1
#             k += 1
#
#         while j < len(right_arr):
#             arr[k] = right_arr[j]
#             j += 1
#             k += 1
#
#     return arr
# print(merge_sort([random.randint(0, 50) for _ in range(30)]))

# def heapify(arr, heap_size, root_index):
#     largest = root_index
#     left_child = 2 * root_index + 1
#     right_child = 2 * root_index + 2
#
#     if left_child < heap_size and arr[left_child] > arr[largest]:
#         largest = left_child
#
#     if right_child < heap_size and arr[right_child] > arr[largest]:
#         largest = right_child
#
#     if largest != root_index:
#         arr[largest], arr[root_index] = arr[root_index], arr[largest]
#         heapify(arr, heap_size, largest)
#
# def heap_sort(arr):
#     #max-heap
#     for i in range(len(arr) // 2 - 1, -1, -1):
#         heapify(arr, len(arr), i)
#
#     #sorting
#     for i in range(len(arr) - 1, 0, -1):
#         arr[i], arr[0] = arr[0], arr[i]
#         heapify(arr, i, 0)
#
#     return arr
#
# print(heap_sort([4, 10, 8, 6, 7, 11, 15, 9, 0, 18]))


def quick_sort(arr):
    pass

def counting_sort(arr):
    slot = [0] * 5
    for i in arr:
        slot[i] += 1

    res = []
    for i in range(len(slot)):
        res = slot[i] * i

    return res
print(counting_sort([0,4,4,4,4,3,3,3,1,1,2,2,2,2,2,1,1,1,1]))

def radix_sort(arr):
    pass

# class TestAllSorts(unittest.TestCase):
#     pass

# if __name__ == '__main__':
#     unittest.main()