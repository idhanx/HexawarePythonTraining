def find_pairs(vouchers, target):
    matches = []
    for i in range(len(vouchers)):
        for j in range(i + 1, len(vouchers)):
            if vouchers[i] + vouchers[j] == target:
                matches.append((vouchers[i],
                                vouchers[j]))
    return matches


if __name__ == "__main__":
    print(find_pairs([20, 40, 60, 80], 100))
