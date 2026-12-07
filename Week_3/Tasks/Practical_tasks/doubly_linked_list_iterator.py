class DoublyLinkedListWithIterator:
    class Node:
        def __init__(self, value):
            self.value = value
            self.next = None
            self.prev = None

    def __init__(self):
        self.head = None
        self.tail = None

    def __iter__(self):
        current = self.head
        while current:
            yield current
            current = current.next

    def iter_reverse(self):
        current = self.tail
        while current:
            yield current.value
            current = current.prev

    def append(self, value):
        new_node = self.Node(value)
        if not self.head:
            self.head = new_node
            self.tail = new_node
            return

        new_node.next = None
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def search(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current.value
            current = current.next
        return None

    def delete(self, value):
        if not self.head:
            return

        if self.tail.value == value:
            self.tail = self.tail.prev
            self.tail.next = None
            return

        current = self.head
        while current is not None:
            if current.value == value:
                current.prev.next = current.next
                current.next.prev = current.prev
                return
            current = current.next

    # def append(self, value):
    #     new_node = self.Node(value)
    #     if not self.head:
    #         self.head = new_node
    #         return
    #
    #     current = self.head
    #     prev = self.prev
    #
    #     while current:
    #         prev = current
    #         current = current.next
    #
    #     current = new_node
    #     current.prev = prev
    #     prev.next = current

ll = DoublyLinkedListWithIterator()
ll.append(10)
ll.append(30)
ll.append(20)