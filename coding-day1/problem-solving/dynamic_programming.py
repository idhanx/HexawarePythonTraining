def min_vouchers(amount, values):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for v in values:
            if v <= a:
                dp[a] = min(dp[a], dp[a - v] + 1)
    return dp[amount], dp


if __name__ == "__main__":
    best, table = min_vouchers(6, [1, 3, 4])
    print("Minimum:", best)
    print("DP table:", table)
