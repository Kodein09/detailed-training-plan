import time
import random
import unittest
import numpy as np
import matplotlib.pyplot as plt


def bubble_sort(arr):
    for i in range(0, len(arr) - 1):
        swapped = False
        for j in range(0, len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

def selection_sort(arr):
    for i in range(0, len(arr) - 1):
        current_minimum = i
        for j in range(i, len(arr)):
            if arr[current_minimum] > arr[j]:
                current_minimum = j
        arr[current_minimum], arr[i] = arr[i], arr[current_minimum]
    return arr
print(selection_sort([i for i in range(0, 10000)]))

def insertion_sort(arr):
    pass

def merge_sort(arr):
    pass

def quicksort(arr):
    pass

def heap_sort(arr):
    pass

def graphs_dependency():
    x_bubble, x_selection = [], []
    y_bubble, y_selection = [], []

    generate_array = [random.randint(0, 100_000) for _ in range(0, 20_000)]
    print(generate_array)

    for size in range(100, 2001, 50):
        arr = generate_array[:size]

        start_time = time.time()
        bubble_sort(arr.copy())
        x_bubble.append(size)
        end_time = time.time()
        elapsed_time = end_time - start_time
        y_bubble.append(elapsed_time)

        start_time = time.time()
        selection_sort(arr.copy())
        x_selection.append(size)
        end_time = time.time()
        elapsed_time = end_time - start_time
        y_selection.append(elapsed_time)

    fig, ax = plt.subplots()
    ax.plot(x_bubble, y_bubble)
    ax.plot(x_selection, y_selection)

    return plt.show()

graphs_dependency()

# class TestSorts(unittest.TestCase):
#     def test_bubble_sort(self):
#         pass
#
#     def test_selection_sort(self):
#         pass
#
#     def test_insertion_sort(self):
#         pass
#
#     def test_merge_sort(self):
#         pass
#
#     def test_quicksort(self):
#         pass
#
#     def test_heap_sort(self):
#         pass
#
# if __name__ == '__main__':
#     unittest.main()