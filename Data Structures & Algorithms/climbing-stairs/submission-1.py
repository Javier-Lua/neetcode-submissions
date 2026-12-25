class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0 for _ in range(n + 1)] # dp[i] -> how many steps to reach step n from step i
        dp[n], dp[n - 1] = 1, 1 # 1 way each
        for i in range(len(dp) - 3, -1, -1):
            dp[i] = dp[i + 1] + dp[i + 2]
        return dp[0]
        