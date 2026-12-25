class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # top of staircase is step j + 1, where j == len(cost)
        # let dp[i] be the min cost to reach j + 1 at step i
        top = len(cost)
        dp = [0 for _ in range(top + 1)]
        dp[top] = 0 # since already at the top, don't need to pay for anything
        dp[top - 1] = cost[top - 1]
        for i in range(len(dp) - 3, -1, -1):
            dp[i] = cost[i] + min(dp[i + 1], dp[i + 2])
        return min(dp[0], dp[1]) # Choose to start at index 0 or 1