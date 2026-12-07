# array = [i for i in range(1, 101, 1)]
#
# def josephus(arr):
#     count = 0
#     new_arr = []
#     for i in range(len(arr)):
#         count += 1
#         if count == 19:
#             new_arr.append(arr[i])
#             count = 0
#     for j in new_arr:
#         if j in arr:
#             arr.remove(j)
#     if len(arr) <= 1:
#         return arr
#     else:
#         josephus(arr)
#     return arr

#print(josephus(array))

class CircularSinglyLinkedList:
    class Node:
        def __init__(self, value):
            self.value = value
            self.next = None

    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, value):
        new_node = self.Node(value)
        if not self.head:
            self.head = new_node
            self.head.next = self.head
            self.size += 1
            return

        current = self.head
        while current.next is not self.head:
            current = current.next

        current.next = new_node
        new_node.next = self.head
        self.size += 1
        return

    def search(self, value):
        current = self.head
        while current:
            if current.value == value:
                return current.value
        return None

    def josephus_flavius(self, k=19):
        result = []

        prev = self.head
        while prev.next is not self.head:
            prev = prev.next

        count = 1
        current = self.head
        while current and self.size >= 1:
            if count == k:
                result.append(current.value)

                prev.next = current.next
                if current == self.head:
                    self.head = current.next

                current = current.next
                count = 1
                self.size -= 1
            else:
                prev = current
                current = current.next
                count += 1
        return result

circular = CircularSinglyLinkedList()

for i in range(1, 101, 1):
    circular.append(i)

print(circular.josephus_flavius())