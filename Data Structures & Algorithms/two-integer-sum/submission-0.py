"""
Time & Space complexity: 
Time  complexity: O (n^2)
Space Complexity: O (1)
"""

#  (My first version)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range (len(nums)-1):
            for j in range (i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

