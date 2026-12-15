def longest_with_one_absence(days):
    left = absent = best = 0
    for right, day in enumerate(days):
        absent += (day == 0)
        while absent > 1:
            absent -= (days[left] == 0)
            left += 1
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    days = [1, 1, 0, 1, 1, 1, 0, 1]
    print(longest_with_one_absence(days))
