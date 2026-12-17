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