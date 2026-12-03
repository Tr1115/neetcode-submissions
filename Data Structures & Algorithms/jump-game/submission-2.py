class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        curr = n-1
        for j in range(n-2, -1, -1):
            if j + nums[j] >= curr:
                curr = j 

        return curr == 0
        
