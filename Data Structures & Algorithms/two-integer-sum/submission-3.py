# (My second tried)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range (len(nums)):
            if target - nums[i] in nums:
                index = nums.index(target - nums[i])
                if index == i:
                    continue
                else:
                    return sorted([i, index])       

"""
the time complexity is O(n²), not O(n) or O(n log n). 
It also doesn't use a hash map: it searches a list, which is much slower
The algorithm in the second version is similar with the below hash map method,
but I tried using the data structure, list, which spend more time complexity to search the index of item. 
"""   