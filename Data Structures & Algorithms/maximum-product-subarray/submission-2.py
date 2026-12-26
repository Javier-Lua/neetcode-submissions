class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxDP = [0 for _ in range(len(nums))]
        minDP = maxDP.copy()
        # let maxDP[i] be the max product subarray that ends at nums[i]
        # let minDP[i] be the min product subarray that ends at nums[i]
        maxDP[0], minDP[0] = nums[0], nums[0]
        for i in range(1, len(maxDP)):
            maxDP[i] = max(nums[i], maxDP[i - 1] * nums[i], minDP[i - 1] * nums[i])
            minDP[i] = min(nums[i], maxDP[i - 1] * nums[i], minDP[i - 1] * nums[i])
        return max(maxDP)