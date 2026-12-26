class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1 for i in range(len(nums))]
        # let dp[i] be the (length of the longest strictly
        # increasing subsequence that ends at nums[i], largest nums so far)
        for i in range(1, len(dp)):
            for j in range(i):
                if nums[j] < nums[i]: # at dp[i] we can add nums[i] to the end as nums[i] > nums[j]
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)
        
