class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_reach = 0
        for i in range(len(nums)-1):
            max_reach = max(max_reach,i+nums[i])
            if nums[i] == 0 and max_reach <= i:
                return False
        return True