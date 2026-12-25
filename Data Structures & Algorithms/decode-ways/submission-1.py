class Solution:
    def numDecodings(self, s: str) -> int:\
        # let dp[i] = number of ways to decode the first i characters.
        dp = [0 for _ in range(len(s) + 1)]
        dp[0] = 1 # 1 way to decode 0 characters
        for i in range(1, len(dp)):
            if s[i - 1] != "0":
                dp[i] = dp[i - 1] # Case: Separate
            if i >= 2 and 9 < int(s[i - 2: i]) < 27:
                # Case: Join the current character and the one 
                # before it, but separate the second last and third last character
                dp[i] += dp[i - 2]
        return dp[-1]
            