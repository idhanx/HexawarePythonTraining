def longest_unique(s):
    left = best = 0
    seen = set()
    for right, ch in enumerate(s):
        while ch in seen:
            seen.remove(s[left])
            left += 1
        seen.add(ch)
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    print(longest_unique("abcabcbb"))
