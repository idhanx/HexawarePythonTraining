def longest_streak(attendance):
    current = best = 0
    for day in attendance:
        if day == 1:
            current += 1
        else:
            current = 0
        best = max(best, current)
    return best


if __name__ == "__main__":
    attendance = [1, 1, 0, 1, 1, 1, 0, 1]
    print("Longest streak:", longest_streak(attendance))
