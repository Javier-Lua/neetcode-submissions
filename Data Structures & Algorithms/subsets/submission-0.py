class Solution:
    def subsets(self, nums: List[int], start=None) -> List[List[int]]:
        if start is None:
            start = 0
        if len(nums) <= start:
            return [[]]
        else:
            other = self.subsets(nums, start + 1)
            curr = [subset + [nums[start]] for subset in other]
            other.extend(curr)
            return other