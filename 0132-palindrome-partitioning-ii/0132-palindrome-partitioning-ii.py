class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        dp = list(range(-1, n))

        def expand(left: int, right: int) -> None:
            while left >= 0 and right < n and s[left] == s[right]:
                dp[right + 1] = min(dp[right + 1], dp[left] + 1)
                left -= 1
                right += 1

        for i in range(n):
            expand(i, i)
            expand(i, i + 1)

        return dp[n]