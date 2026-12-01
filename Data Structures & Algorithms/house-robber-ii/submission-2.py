class Solution:
    def rob(self, nums: List[int]) -> int:
        
        n = len(nums)

        if n == 1:
            return nums[0]

        S1 = [0] * n
        S2 = [0] * n

        # Rob final house --> can't rob first house
        S1[0] = 0
        S1[1] = nums[1]

        # Don't rob final house --> can rob first house
        S2[0] = nums[0]
        S2[1] = max(nums[0], nums[1])

        for i in range(2, n):
            S1[i] = max(S1[i-2] + nums[i], S1[i-1])
            S2[i] = max(S2[i-2] + nums[i], S2[i-1])

        return max(S1[n-1], S2[n-2])