def total_fees(fees, low, high):
    if low == high:
        return 0
    if high - low == 1:
        return fees[low]
    mid = (low + high) // 2
    left = total_fees(fees, low, mid)
    right = total_fees(fees, mid, high)
    return left + right


if __name__ == "__main__":
    fees = [100, 200, 150, 50]
    print(total_fees(fees, 0, len(fees)))
