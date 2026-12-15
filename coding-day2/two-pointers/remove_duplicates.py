def unique(nums):
    write = 0
    for read in range(len(nums)):
        if write == 0 or nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return nums[:write]


if __name__ == "__main__":
    print(unique([1, 1, 2, 2, 3, 4, 4]))
