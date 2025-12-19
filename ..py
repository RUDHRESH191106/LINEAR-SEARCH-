def moveZeros(nums):
    pos = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[pos] = nums[i]
            pos += 1
    for i in range(pos, len(nums)):
        nums[i] = 0
nums = [0,1,4,0,5,2]
moveZeros(nums)
print(nums)