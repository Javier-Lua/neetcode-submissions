from math import inf

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # THIS does not work, can't use the previous information 
        # to derive the current i for this state def:
        # let dp[i] be the min no. of coins to make up exact target amount
        # given coins[:i + 1]

        # Use this instead:
        # let dp[i] be the min. no. of coins to make up exactly amount i
        dp = [inf for _ in range(amount + 1)]
        dp[0] = 0
        for i in range(1, len(dp)):
            for coin in coins:
                if i - coin >= 0:
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        return dp[-1] if dp[-1] != inf else -1
