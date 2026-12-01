class Solution:
    def numDecodings(self, s: str) -> int:
        memo = [-1] * (len(s) + 1)
        memo[len(s)] = 1
        return self.helper(memo, s, 0)

    def helper(self, memo: list[int], s: str, index: int) -> int:
        if memo[index] != -1:
            return memo[index]

        if s[index] == '0':
            return 0

        res = self.helper(memo, s, index+1)
        num2 = int(s[index:index+2])
        if index + 1 < len(s) and num2 >= 10 and num2 <= 26:
            res += self.helper(memo, s, index+2)
        memo[index] = res
        return res
