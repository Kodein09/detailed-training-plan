
class PriorityQueue:
    def __init__(self):
        self.queue = []

    def heapify_up(self, child_index):
        while child_index > 0:
            parent = (child_index - 1) // 2
            if self.queue[child_index] > self.queue[parent]:
                self.queue[child_index], self.queue[parent] = self.queue[parent], self.queue[child_index]
                child_index = parent
            else:
                break

    def heapify_down(self, heap_size, root_index):
        largest = root_index
        left_child = (2 * root_index) + 1
        right_child = (2 * root_index) + 2

        if left_child < heap_size and self.queue[left_child] > self.queue[largest]:
            largest = left_child

        if right_child < heap_size and self.queue[right_child] > self.queue[largest]:
            largest = right_child

        if largest != root_index:
            self.queue[largest], self.queue[root_index] = self.queue[root_index], self.queue[largest]
            self.heapify_down(heap_size, largest)

    def enqueue(self, value):
        self.queue.append(value)
        self.heapify_up(len(self.queue) - 1)

    def dequeue(self):
        if len(self.queue) == 0:
            return None

        root = self.queue[0]    # Поместили наибольший элемент (корень) в переменную
        last = self.queue.pop()    # Удаляем последний элемент массива именно в pop() за O(1), вместо pop(0), это бы заняло O(n) по асимптотической временной сложности.

        if len(self.queue) > 0:    # Если длина массива будет больше 0
            self.queue[0] = last    # Тогда помещаем в корень последний элемент
            self.heapify_down(len(self.queue), 0)    # В этом случае просеиваем вниз элемент корня не корректного дерева

        return root

    def front(self):
        return self.queue[0]

    def rear(self):
        return self.queue[-1]

    def is_empty(self):
        return len(self.queue) == 0