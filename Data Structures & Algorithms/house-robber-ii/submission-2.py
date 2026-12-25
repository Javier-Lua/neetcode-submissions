class Solution:
    def robLinear(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        dp = [0 for i in range(len(nums))]
        # let dp[i] be the max amount of money without alerting polic from house 0 to house i
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1]) # cannot rob both as adjacent
        for i in range(2, len(dp)):
            dp[i] = max(dp[i - 1], nums[i] + dp[i - 2])
        return dp[-1]
    
    def rob(self, nums: List[int]) -> int:
        # Find the max( max of linear houses without first house vs max of linear houses without last house )
        if len(nums) == 1:
            return nums[0]
        return max(self.robLinear(nums[1:]), self.robLinear(nums[:-1]))