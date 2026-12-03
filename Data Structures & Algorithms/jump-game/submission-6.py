class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # maxReach = farthest index we can reach so far
        maxReach = 0
        
        # total length of array
        n = len(nums)

        # iterate through each index
        for i in range(n):

            # If current index is beyond what we can reach → we are stuck
            if i > maxReach:
                return False

            # Update the farthest we can reach from here
            # Either keep old maxReach or extend it using current position
            maxReach = max(maxReach, i + nums[i])

            # If we can already reach (or cross) last index → success
            if maxReach >= n - 1:
                return True

        # If we never got stuck, we can reach the end
        return True