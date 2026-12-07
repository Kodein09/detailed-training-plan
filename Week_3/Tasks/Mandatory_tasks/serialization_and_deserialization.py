import json

class DynamicArray:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.array = [None] * self._capacity
        self._count = 0

    def __str__(self):
        return str(self.array[:self._count])

    def __getitem__(self, index):
        if not (0 <= index <= self._count):
            raise IndexError("Index out of range")
        return self.array[index]
    def __setitem__(self, index, value):
        if not (0 <= index < self._count):
            raise IndexError("Index out of range")
        else:
            self.array[index] = value

    def to_dict(self):
        """Serialization"""
        return {
            'capacity': self._capacity,
            'count': self._count,
            'array': self.array[:self._count]
        }

    @classmethod
    def from_dict(cls, data):
        """Deserialization"""
        assert isinstance(data, dict), "Data must be a dictionary"
        assert "capacity" in data and "array" in data, "Missing keys"
        assert isinstance(data["array"], list), "Array must be list"
        assert isinstance(data["capacity"], int) and data["capacity"] > 0, "Capacity must be a positive integer"
        obj = cls(data["capacity"])
        for value in data["array"]:
            obj.append(value)
        return obj

    def _resize(self, new_capacity):
        new_array = [None] * new_capacity
        for i in range(self._count):
            new_array[i] = self.array[i]
        self.array = new_array
        self._capacity = new_capacity

    def append(self, value):
        if self._count == self._capacity:
            self._resize(self._capacity * 2)

        self.array[self._count] = value
        self._count += 1

    def pop(self):
        if self._count == 0:
            raise ValueError("Popped from empty array")

        value = self.array[self._count - 1]
        self.array[self._count - 1] = None
        self._count -= 1

        if self._count < self._capacity // 4:
            self._resize(self._capacity // 2)

        return value

    def insert(self, index, value):
        if self._count == self._capacity:
            self._resize(self._capacity * 2)

        for i in range(self._count, index, -1):
            self.array[i] = self.array[i - 1]

        self.array[index] = value
        self._count += 1

    def size(self):
        return self._count

dynamic_array = DynamicArray()
dynamic_array.append(125)
dynamic_array.append(530)

array_dict = dynamic_array.to_dict()
json_dynamic_array = json.dumps(array_dict)

#Stack
class Stack:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.stack = [None] * self._capacity
        self._count = 0

    def to_dict(self):
        return {
            "count": self._count,
            "capacity": self._capacity,
            "stack": self.stack
        }

    @classmethod
    def from_dict(cls, data):
        obj = cls(data["capacity"])
        for i in range(data["count"]):
            obj.push(data["stack"][i])
        return obj

    def _resize(self, new_capacity):
        new_stack = [None] * new_capacity
        for i in range(self._count):
            new_stack[i] = self.stack[i]
        self.stack = new_stack
        self._capacity = new_capacity

    def push(self, value):
        """Push element to back"""
        if self._count == self._capacity:
            self._resize(self._capacity * 2)

        self.stack[self._count] = value
        self._count += 1

    def pop(self):
        """Popped last element"""
        if self._count == 0:
            raise ValueError("Popped from empty stack")

        value = self.stack[self._count - 1]
        self.stack[self._count - 1] = None
        self._count -= 1

        if self._count < self._capacity // 4:
            self._resize(self._capacity // 2)

        return value

    def peek_rear(self):
        """Peek last element"""
        if self._count == 0:
            return None

        return self.stack[self._count - 1]

    def is_empty(self):
        """Check if stack is empy"""
        return self._count == 0

    def size(self):
        """Return size of a stack"""
        return self._count

stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)
stack_dict = stack.to_dict()
json_dumps_stack = json.dumps(stack_dict)
print(json_dumps_stack)

data = json.loads(json_dumps_stack)
restored_stack = stack.from_dict(data)
print(restored_stack.to_dict())

class Queue:
    def __init__(self, _capacity=8):
        self._capacity = _capacity
        self.queue = [None] * _capacity
        self._count = 0

    def to_dict(self):
        return {
            "count": self._count,
            "queue": self.queue,
            "capacity": self._capacity
        }

    @classmethod
    def from_dict(cls, data):
        obj = cls(data["capacity"])
        for i in range(data["count"]):
            obj.enqueue(data["queue"][i])
        return obj

    def _resize(self, new_capacity):
        new_queue = [None] * new_capacity
        for i in range(self._count):
            new_queue[i] = self.queue[i]
        self.queue = new_queue
        self._capacity = new_capacity

    def enqueue(self, value):
        if self._count == self._capacity:
            self._resize(self._capacity * 2)

        self.queue[self._count] = value
        self._count += 1

    def dequeue(self):
        value = self.queue[self._count - 1]
        self.queue[self._count] = None
        self._count -= 1

        if self._count < self._capacity // 4:
            self._resize(self._capacity // 2)

        return value

    def front(self):
        return self.queue[0]

    def rear(self):
        return self.queue[self._count - 1]

    def is_empty(self):
        return self._count == 0

    def size(self):
        return self._count

q = Queue()
que_dict = q.to_dict()
json_dumps_que = json.dumps(que_dict)
print("Queue serialization:", json_dumps_que)

data = json.loads(json_dumps_que)
restored_que = q.from_dict(data)
print("Queue deserialization:", restored_que.to_dict())