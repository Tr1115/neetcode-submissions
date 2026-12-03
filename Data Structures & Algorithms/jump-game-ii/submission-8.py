class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [float('inf')] * n
        dp[n - 1] = 0

        for i in range(n - 2, -1, -1):
            a = dp[i + nums[i]] + 1 if i + nums[i] < n else 1
            b = dp[i + 1] + 1
            dp[i] = min(a, b)

        return dp[0]