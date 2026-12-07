class HashTableWithArray:
    def __init__(self, size=10):
        self.size = size
        self.bucket = [[] for _ in range(size)]
        self.count = 0

    def hash_function(self, value):
        return sum(ord(c) for c in value) % self.size

    def load_factor(self):
        return self.count / self.size

    def rehash(self):
        old_bucket = self.bucket
        self.size *= 2
        self.bucket = [[] for _ in range(self.size)]
        self.count = 0
        for bucket in old_bucket:
            for value in bucket:
                self.add(value)

    def add(self, value):
        if self.contains(value):
            return

        if self.load_factor() > 0.7:
            self.rehash()

        index = self.hash_function(value)
        self.bucket[index].append(value)
        self.count += 1


    def contains(self, value):
        index = self.hash_function(value)
        return value in self.bucket[index]


    def remove(self, value):
        index = self.hash_function(value)
        if value in self.bucket[index]:
            self.bucket[index].remove(value)
            self.count -= 1