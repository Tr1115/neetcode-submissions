class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        count = n
        for i in range(n):
            dp[i][i] = True
        for i in range(n-1):
            if s[i] == s[i+1]:
                dp[i][i+1] = True
                count += 1

        for l in range(2, n):
            for start in range(n-l):
                if s[start] == s[start+l] and dp[start+1][start+l-1]:
                    dp[start][start+l] = True
                    count += 1
        
        return count