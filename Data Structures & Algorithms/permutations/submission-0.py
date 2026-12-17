class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]
        else:
            exclude = self.permute(nums[1:])
            res = []
            for idx, comb in enumerate(exclude):
                i = 0
                while i <= len(comb):
                    res.append(comb[:i] + [nums[0]] + comb[i:])
                    i += 1
            return res
