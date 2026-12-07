import unittest
from collections import deque

class TwoWayQueue:
    def __init__(self):
        self.queue = deque()

    def push(self, value):
        self.queue.append(value)
        return value

    def pop_left(self):
        if not self.empty():
            return self.queue.popleft()
        return None

    def pop_right(self):
        if not self.empty():    # Проверка на то, что очередь не пуста
            return self.queue.pop()
        return None    # В ином случае возвращаю None

    def size(self):
        return len(self.queue)

    def first_peek(self):
        if not self.empty():
            return self.queue[0]
        return None

    def last_peek(self):
        if not self.empty():
            return self.queue[-1]
        return None

    def empty(self):
        return not bool(self.queue)

queue = TwoWayQueue()
print('Push:', queue.push(1))
print('Push:', queue.push(635))
print('Push:', queue.push(19))
print('Push:', queue.push(29))
print('Size:', queue.size())
print('First peek:', queue.first_peek())
print('Last peek:', queue.last_peek())
print('Pop left:', queue.pop_left())
print('Pop right:', queue.pop_right())
print(queue.queue)
print('Size:', queue.size())

class TestQueue(unittest.TestCase):
    def setUp(self):
        self.queue = TwoWayQueue()

    def test_push(self):
        self.assertEqual(self.queue.push(10), 10)

    def test_pop_left(self):
        self.queue.push(45)
        self.queue.push(27)
        self.assertEqual(self.queue.pop_left(), 45)

    def test_pop_right(self):
        self.queue.push(99)
        self.queue.push(102)
        self.queue.push(19)
        self.assertEqual(self.queue.pop_right(), 19)

    def test_size(self):
        self.queue.push(16)
        self.queue.push(643)
        self.queue.push(29)
        self.queue.push(21)
        self.queue.push(90)
        self.assertEqual(self.queue.size(), 5)

    def test_first_peek(self):
        self.queue.push(51)
        self.queue.push(0)
        self.queue.push(873)
        self.assertEqual(self.queue.first_peek(), 51)

    def test_last_peek(self):
        self.queue.push(11)
        self.queue.push(12)
        self.assertEqual(self.queue.last_peek(), 12)

    def test_empty(self):
        self.assertEqual(self.queue.empty(), True)