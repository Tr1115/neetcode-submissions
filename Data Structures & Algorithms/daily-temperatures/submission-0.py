class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = []
        ans = [0] * n
        for i in range(n):
            while stack and temperatures[i] > stack[-1][1]:
                j, t = stack.pop()
                ans[j] = i-j

            if not stack or temperatures[i] <= stack[-1][1]:
                stack.append([i, temperatures[i]])
        
        return ans
