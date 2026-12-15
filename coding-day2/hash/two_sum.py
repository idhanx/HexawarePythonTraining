def two_sum(numbers, target):
    seen = {}
    for i, num in enumerate(numbers):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i
    return None


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))
    print(two_sum([3, 3], 6))
    print(two_sum([1, 2, 3], 10))
