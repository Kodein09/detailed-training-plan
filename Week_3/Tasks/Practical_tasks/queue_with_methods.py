import random
import time
import unittest
import tracemalloc

tracemalloc.start()
start_time = time.time()

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, element):
        self.queue.append(element)
        return element

    def dequeue(self):
        if self.is_empty():
            "Queue is empty."
        return self.queue.pop(0)

    def front_peek(self):
        if self.is_empty():
            return "Queue is empty."
        return self.queue[0]

    def rear(self):
        if self.is_empty():
            return "Queue is empty."
        return self.queue[-1]

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)

my_queue = Queue()
end_time = time.time()
peak, current = tracemalloc.get_traced_memory()
tracemalloc.stop()
elapsed_time = end_time - start_time

print(f"Time: {elapsed_time:.10f}\nPeak: {peak / 1024:.10f}\nCurrent: {current / 1024:.10f}")

print(f"Added: {my_queue.enqueue([random.randint(100, 1000) for _ in range(50)])}")
print(f"Queue: {my_queue.queue}")
print(f"Size: {my_queue.size()}")
print(f"Front peek: {my_queue.front_peek()}")
print(f"Popped element: {my_queue.dequeue()}")
print(f"Enqueue: {my_queue.enqueue(16)}")
print(f"Is empty: {my_queue.is_empty()}")
print(f"Rear: {my_queue.rear()}")
print(f"Size after: {my_queue.size()}")
print(f"Front peek after: {my_queue.front_peek()}")

class TestQueue(unittest.TestCase):
    def setUp(self):
        self.queue = Queue()

    def test_enqueue(self):
        self.queue.enqueue(20)
        self.queue.enqueue(30)
        self.assertEqual(self.queue.enqueue(10), 10)

    def test_dequeue(self):
        self.queue.enqueue(9)
        self.queue.enqueue(874)
        self.queue.enqueue(29)
        self.assertEqual(self.queue.dequeue(), 9)

    def test_front_peek(self):
        self.queue.enqueue(4)
        self.queue.enqueue(6)
        self.assertEqual(self.queue.front_peek(), 4)

    def test_rear(self):
        self.queue.enqueue(0)
        self.queue.enqueue(85)
        self.queue.enqueue(1632)
        self.queue.dequeue()
        self.assertEqual(self.queue.rear(), 1632)

    def test_is_empty(self):
        self.assertEqual(self.queue.is_empty(), True)

    def test_size(self):
        self.queue.enqueue(561)
        self.queue.enqueue(2)
        self.queue.enqueue(0)
        self.queue.dequeue()
        self.queue.enqueue(95)
        self.assertEqual(self.queue.size(), 3)

if __name__ == '__main__':
    unittest.main()