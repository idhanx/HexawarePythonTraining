def string_index(text, size):
    h = 0
    for ch in text:
        h = (h * 31 + ord(ch)) % size
    return h


if __name__ == "__main__":
    print(string_index("CAT", 11))
    print(string_index("DOG", 11))
