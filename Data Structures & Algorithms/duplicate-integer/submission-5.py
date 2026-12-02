class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # for i in range (len(nums)):
        #     for j in range (i+1, len(nums)):
        #         if nums[i] == nums[j]:
        #             return True

        #         else:
        #             continue
        # return False

        # nums.sort()
        # for i in range (1, len(nums)):
        #     if nums[i] == nums [(i - 1)]:
        #         return True

        # return False

        # seen = set()
        # for num in nums:
        #     if num in seen:
        #         return True
        #     else:
        #         seen.add(num)
        # return False

        return len(set(nums)) < len (nums)
    
    


        