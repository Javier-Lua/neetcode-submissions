class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Keep track of minDP and maxDP
        # where minDP[i] is the min product subarray that ends at nums[i]
        # and maxDP[i] is the max product subarray that ends at nums[i]
        # keep track of two DPs because the smallest negative can give the
        # largest positive when multiplied with a negative number
        minDP = [0 for _ in range(len(nums))]
        maxDP = [0 for _ in range(len(nums))]
        minDP[0], maxDP[0] = nums[0], nums[0]
        for i in range(1, len(minDP)):
            maxDP[i] = max(nums[i], nums[i] * maxDP[i - 1], nums[i] * minDP[i - 1])
            minDP[i] = min(nums[i], nums[i] * maxDP[i - 1], nums[i] * minDP[i - 1])
        return max(maxDP)