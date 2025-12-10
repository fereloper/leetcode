nums = [3, 3]

def twoSum(nums, target):
    indexMap = {}

    for index, num in enumerate(nums):
        complement = target - num

        if complement in indexMap:
            return [indexMap[complement], index]
        indexMap[num] = index

print(twoSum(nums, 6))