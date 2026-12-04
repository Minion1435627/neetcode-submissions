class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range (len(nums)):
            if target - nums[i] in nums:
                index = nums.index(target - nums[i])
                if index == i:
                    continue
                else:
                    return sorted([i, index])          