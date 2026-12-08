class Solution:
	def hasDuplicate(self, nums: List[int]) -> bool:
	   return len(set(nums)) < len (nums)

"""
Time & Space complexity: 
Time  complexity: O (n)
Space Complexity: O (n)
"""