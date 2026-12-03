class Solution:
    def canJump(self, nums: List[int]) -> bool:
        reach = 0
        for j, val in enumerate(nums):
            if reach < j:
                return False

            reach = max(reach, j+val)
        return True 