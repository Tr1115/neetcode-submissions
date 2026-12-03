class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        ans = [False] * n
        ans[n-1] = True 
        for j in range(n-2, -1, -1):
            if j + nums[j] >= n-1:
                ans[j] = True
            else:
                for k in range(1, nums[j] + 1):
                    if ans[j + k]:
                        ans[j] = True
                        break

        return ans[0]
        
