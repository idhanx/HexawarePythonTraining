def hash_index(key, size):
    return key % size


if __name__ == "__main__":
    for key in [11, 16, 22, 9, -3]:
        print(key, "->", hash_index(key, 5))
