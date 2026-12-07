import unittest

class StackOnArray:
    def __init__(self):
        self.stack = []

    def push(self, element):
        self.stack.append(element)
        return element

    def pop(self):
        if self.is_empty():
            return "Stack is empty."
        return self.stack.pop()
    def size(self):
        return len(self.stack)

    def last_peek(self):
        return self.stack[-1]

    def is_empty(self):
        return not bool(self.stack)

class TestStack(unittest.TestCase):
    pass