# import random
# import time
# import unittest
# import tracemalloc
#
# tracemalloc.start()
# def counting_sort_limited_range(arr):
#     if not all(isinstance(x, int) for x in arr):
#         raise TypeError("Only digits.")
#
#     max_value = 4
#     count = [0] * (max_value + 1)
#
#     for i in arr:
#         count[i] += 1
#
#     sorted_arr = []
#     for i in range(len(count)):
#         j = count[i]
#         sorted_arr.extend([i] * j)
#
#     return sorted_arr
#
# start_time = time.time()
# print(counting_sort_limited_range([random.randint(0,4) for _ in range(10000)]))
# end_time = time.time()
# peak, current = tracemalloc.get_traced_memory()
# tracemalloc.stop()
#
# elapsed_time = end_time - start_time
#
# print(f"Peak: {peak / 1024:.5f}, Current: {current / 1024:.5f}\nRunning time: {elapsed_time:.5f}")
#
# class TestCountingSortLimitedRange(unittest.TestCase):
#     def test_counting_sort(self):
#         self.assertEqual(counting_sort_limited_range([0,0,4,4,4,3,3,3,2,2,1,3,1,1,2,2,0,0]), [0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4])
#
#     def test_empty_array(self):
#         self.assertEqual(counting_sort_limited_range([]), [])
#
#     def test_invalid_value(self):
#         with self.assertRaises(TypeError):
#             counting_sort_limited_range(['a', 'Hello', True, False, 1, 2, -1024.532])
#
# if __name__ == '__main__':
#     unittest.main()