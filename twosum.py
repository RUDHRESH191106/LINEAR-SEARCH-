def twoSum(nums,target):
    index_map = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in index_map:
            return [index_map[complement],i]
        
        index_map[num] = i
nums = [-6, 7, 1, -7, 6, 2]
target = 3
print(twoSum(nums, target))