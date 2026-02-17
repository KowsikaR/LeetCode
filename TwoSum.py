def twoSum(nums, target: int):
    d = {}
    for i,v in enumerate(nums):
        if(target - v in d):
            return([i, d[target-v]])
        d[v] = i