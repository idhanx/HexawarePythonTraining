def insert(table, key):
    m = len(table)
    for i in range(m):
        j = (key % m + i) % m
        if table[j] is None or table[j] == key:
            table[j] = key
            return
    raise OverflowError("Table is full")


if __name__ == "__main__":
    table = [None] * 5
    for key in [11, 16, 21, 9]:
        insert(table, key)
    print(table)
