class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = True
        for i in range(n-1):
            dp[i][i+1] = s[i] == s[i+1]

        for l in range(2, n):
            for start in range(n-l):
                if s[start] == s[start+l] and dp[start+1][start+l-1]:
                    dp[start][start+l] = True
        
        for l in range(n-1, 0, -1):
            for start in range(n-l):
                if dp[start][start+l]:
                    return s[start:start+l+1]
        
        return s[0]