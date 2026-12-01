class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        diffs = {nums[0]}

        for num in nums[1:]:
            curr = set()

            for val in diffs:
                curr.add(val + num)
                curr.add(abs(val - num))

            diffs = curr

        return 0 in diffs