class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums) 
        if total % 2 == 1:
            return False

        def dfs(index: int, remaining: int) -> bool:
            if index >= len(nums):
                return False
                
            if remaining == 0:
                return True
            
            return dfs(index + 1, remaining - nums[index]) or dfs(index + 1, remaining)
        
        return dfs(0, total / 2)