class HashTable:
    def __init__(self, size=5):
        if size <= 0:
            raise ValueError("size must be positive")
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def index(self, key):
        return key % self.size

    def put(self, key, value):
        bucket = self.buckets[self.index(key)]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key, default=None):
        bucket = self.buckets[self.index(key)]
        for k, v in bucket:
            if k == key:
                return v
        return default

    def delete(self, key):
        bucket = self.buckets[self.index(key)]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                return True
        return False


if __name__ == "__main__":
    records = [(11, "Ana"), (16, "Ravi"), (22, "Kiran"),
               (9, "Meera")]
    table = HashTable(5)
    for key, value in records:
        table.put(key, value)

    print("Buckets:", table.buckets)
    print("16:", table.get(16))
    table.put(16, "Rahul")
    print("Updated:", table.get(16))
    print("Deleted:", table.delete(11))
    print("Missing:", table.get(11, "Not found"))
