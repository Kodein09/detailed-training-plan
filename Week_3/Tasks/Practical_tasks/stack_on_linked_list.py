class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class StackOnLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        if self.length == 0:
            self.tail = new_node
        self.length += 1

    def pop(self):
        if self.length == 0:
            raise IndexError("Stack is empty")
        value = self.head.value
        self.head = self.head.next
        self.length -= 1
        if self.length == 0:
            self.tail = None
        return value

    def is_empty(self):
        return self.length == 0

    def size(self):
        return self.length