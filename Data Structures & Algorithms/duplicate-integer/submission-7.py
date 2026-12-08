class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        for i in range (1, len(nums)):
            if nums[i] == nums [(i - 1)]:
                return True
        return False

"""
.sort()

Time & Space complexity: 
Time  complexity: O (nlogn)
Space Complexity: O (n) or O (1)
"""