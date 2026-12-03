class Solution:
    def jump(self, nums: List[int]) -> int:

        n = len(nums)
        farthest = 0
        possible = 0 
        total = 0 

        for i in range(n - 1): #don't jump from the last element. You jump TO it
            farthest = max(farthest, i + nums[i])
            if i == possible:
                total += 1
                possible = farthest
        return total