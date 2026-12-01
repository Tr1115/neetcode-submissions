class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        curMin, curMax = 1, 1

        for num in nums:
            a = curMax * num
            b = curMin * num
            curMax = max(a, b, num)
            curMin = min(a, b, num)
            res = max(res, curMax)
        return res