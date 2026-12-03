class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [float('inf')] * n
        dp[0] = 0 
        for i in range(n):
            if dp[i] != 'inf':
                # print(i)
                # print(nums[i])
                # print('...')
                for j in range(i + 1, i + nums[i] + 1):
                    # print(j)
                    if j >= n:
                        break
                    dp[j] = min(dp[j], dp[i] + 1)
            # print(dp)
        
        # print(dp)
        return dp[n-1]