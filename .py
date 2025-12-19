def find_first_index(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1

nums = [1, 3, 5, -4, 1]
target = 1
print(find_first_index(nums, target))
