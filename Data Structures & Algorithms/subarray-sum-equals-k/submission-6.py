from collections import Counter

class Solution:

    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        prefix_sum = [0 for _ in range(len(nums))]
        prefix_sum[0] = nums[0]
        for i in range(1, len(nums)):
            prefix_sum[i] = prefix_sum[i - 1] + nums[i]
        counter = Counter()
        for prefix in prefix_sum:
            if prefix == k:
                res += 1
            if (prefix - k) in counter:
                res += counter[prefix - k]
            counter[prefix] += 1
        return res
