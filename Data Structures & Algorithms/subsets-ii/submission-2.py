# IMPORTANT: The algorithm partitions all valid subsets into two mutually exclusive categories: 
# 1. Subsets containing at least one copy of the current number. 
# 2. Subsets containing zero copies of the current number.

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        if not nums:
            return [[]]
        else:
            include = self.subsetsWithDup(nums[1:])
            idx = 1
            while idx < len(nums) and nums[idx] == nums[0]:
                idx += 1
            exclude = self.subsetsWithDup(nums[idx:])
            return [comb + [nums[0]] for comb in include] + exclude