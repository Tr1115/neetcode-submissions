class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        
        ans = 0
        biggestNegative = 0
        biggestPositive = 0
        i = 0
        while i < n and nums[i] == 0:
            i += 1
        if nums[i] > 0:
            biggestPositive = nums[i]
        else:
            biggestNegative = nums[i]

        for j in range(i+1, n):
            num = nums[j]
            # ans = max(ans, biggestPositive)
            # print(biggestNegative)
            # print(biggestPositive)
            ans = max(ans, biggestPositive)
            a = biggestPositive
            b = biggestNegative 
            if num < 0:
                biggestPositive = b * num
                biggestNegative = min(num, a * num)
            elif n > 0:
                biggestNegative = b * num 
                biggestPositive = max(num, a * num)
            else:
                k = j
                while k < n and nums[k] == 0:
                    k += 1

                if nums[k] > 0:
                    biggestPositive = nums[k]
                    biggestNegative = 0
                elif nums[k] < 0:
                    biggestNegative = nums[k]
                    biggestPositive = 0
                
                j = k+1
                
        ans = max(ans, biggestPositive)

        # print(biggestNegative)
        # print(biggestPositive)
        return ans
