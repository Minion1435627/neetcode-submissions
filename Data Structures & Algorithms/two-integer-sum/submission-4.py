"""
Time & Space complexity: 
Time  complexity: O (n)
Space Complexity: O (n)
"""
# (hinted)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, value in enumerate(nums):
            diff = target - nums[i]
            if  diff in seen:
                return [seen[diff], i]
            seen[value] = i


"""
The basic idea of hash map is to use one dictionary and put the seen word in the dictionary. When the next target minus num[I] value can be found in the dictionary. We return the two indices. 
We use the dictionary in this case, since dictionary is using hash rather than list, which should search from the start.

Why a dict lookup is O(1)
A list has no idea where a value is stored, so it has to check element by element.
A dict runs the key through a hash function, which gives the bucket where it's stored, and jumps straight there. How long the dict is doesn't matter.
How to use enumerate?
enumerate() gives you both the index and the value while you loop, so you don't have to manage the index yourself.

"""