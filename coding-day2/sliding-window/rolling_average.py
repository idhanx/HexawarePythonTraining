def rolling_average(scores, k):
    if not 1 <= k <= len(scores):
        raise ValueError("Invalid window size")
    total = sum(scores[i] for i in range(k))
    averages = [total / k]
    for i in range(k, len(scores)):
        total += scores[i] - scores[i - k]
        averages.append(total / k)
    return averages


if __name__ == "__main__":
    scores = [70, 80, 90, 60, 100, 80]
    print([round(x, 2) for x in rolling_average(scores, 3)])
