# def quicksort(arr, left, right):
#     if left < right:
#         partition_pos = partition(arr, left, right)
#         quicksort(arr, left, partition_pos - 1)
#         quicksort(arr, partition_pos + 1, right)
#     return arr
#
# def partition(arr, left, right):
#     i,j,p = left, right -1, arr[right]
#
#     while i < j:
#         while i < right and arr[i] < p:
#             i += 1
#
#         while j > left and arr[j] >= p:
#             j -= 1
#
#         if i < j:
#             arr[i], arr[j] = arr[j], arr[i]
#
#     if arr[i] > p:
#         arr[i], arr[right] = arr[right], arr[i]
#
#     return i
#
# a = [0,7,4,3,1,2,8,6,5]
# print(quicksort(arr=a, left=0, right=len(a) - 1))
#import random


# def quicksort(arr, left, right):
#     if left < right:
#         partition_pos = partition(arr, left, right)
#         quicksort(arr, left, partition_pos - 1)
#         quicksort(arr, partition_pos + 1, right)
#     return arr

# def partition(arr, left, right):
#     pivot = arr[left]
#     i = left + 1
#     j = right
#
#     while True:
#         while i <= j and arr[i] <= pivot:
#             i += 1
#
#         while arr[j] >= pivot and j >= i:
#             j -= 1
#
#         if j < i:
#             break
#         arr[i], arr[j] = arr[j], arr[i]
#
#     arr[left], arr[j] = arr[j], arr[left]
#     return j
#
# a = [0,5,3,2,1,8,6,9]
# print(quicksort(a, 0, len(a) - 1))


# def quicksort(arr, left, right):
#     if left < right:
#         partition_pos = partition(arr, left, right)
#         quicksort(arr, left, partition_pos)
#         quicksort(arr, partition_pos + 1, right)
#     return arr
#
# def partition(arr, left, right):
#     pivot = arr[(left + right) // 2]
#     i = left
#     j = right
#
#     while True:
#         while arr[i] < pivot:
#             i += 1
#         while arr[j] > pivot:
#             j -= 1
#         if i >= j:
#             return j
#
#         arr[i], arr[j] = arr[j], arr[i]
#         i += 1
#         j -= 1
#
# a = [0,5,6,4,3,7,9,8,2,1]
# print(quicksort(a, 0, len(a) - 1))


# def quicksort(arr, left, right):
#     if left < right:
#         partition_pos = partition(arr, left, right)
#         quicksort(arr, left, partition_pos)
#         quicksort(arr, partition_pos + 1, right)
#     return arr
#
# def partition(arr, left, right):
#     pivot = arr[random.randint(left, right)]
#     i = left
#     j = right
#
#     while True:
#         while arr[i] < pivot:
#             i += 1
#         while arr[j] > pivot:
#             j -= 1
#
#         if i >= j:
#             return j
#
#         arr[i], arr[j] = arr[j], arr[i]
#         i += 1
#         j -= 1
# a = [0,7,5,3,4,8,2,9,1]
# print(quicksort(a, 0, len(a) - 1))