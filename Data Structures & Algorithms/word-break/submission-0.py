class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        m = len(wordDict)

        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(n):
            for j in range(m):
                word = wordDict[j]
                t = len(word)
                if dp[i] and i + t <= n and s[i: i + t] == word:
                    dp[i+t] = True
        
        return dp[n] 