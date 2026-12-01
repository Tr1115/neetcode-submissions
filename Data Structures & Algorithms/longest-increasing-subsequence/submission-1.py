class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [None] * n
        dp[n - 1] = (nums[n-1], 1)
        for i in range(n-2, -1, -1):
            dp[i] = (nums[i], 1)
            for j in range(i+1, n):
                if nums[i] < dp[j][0]:
                    dp[i] = (nums[i], max(dp[i][1], dp[j][1] + 1))

        ans = 0
        for i in range(n):
            ans = max(ans, dp[i][1])

        return ans