class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        if not nums or target < 0:
            return []
        elif target == 0:
            return [[]]
        else:
            # include is nums instead of nums[1:] because the same
            # number can be chosen again
            include = self.combinationSum(nums, target - nums[0])
            exclude = self.combinationSum(nums[1:], target)
            res = [comb + [nums[0]] for comb in include] + exclude
            return res

