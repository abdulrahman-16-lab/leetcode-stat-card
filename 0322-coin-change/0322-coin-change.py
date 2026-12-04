class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for x in range(1, amount + 1):
            for coin in coins:
                if x >= coin and dp[x - coin] + 1 < dp[x]:
                    dp[x] = dp[x - coin] + 1
        return dp[amount] if dp[amount] <= amount else -1