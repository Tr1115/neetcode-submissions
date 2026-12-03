class Solution:
    def jump(self, nums: List[int]) -> int:
        nums[len(nums) - 1] = 0

        for i in range(len(nums) - 2, -1, -1):
            a = nums[i + nums[i]] + 1 if (i + nums[i]) < len(nums) else 1
            b = nums[i + 1] + 1 if (nums[i + 1]) < len(nums) else 1

            nums[i] = min(a, b)
        
        return nums[0]