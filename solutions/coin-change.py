# Coin Change
# https://leetcode.com/problems/coin-change/

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = {}
        for i in range(amount+1):
            dp[len(coins), i] = -1
        for j in range(len(coins)):
            dp[j, 0] = 0
        for i in range(len(coins)-1, -1, -1):
            for j in range(1, amount+1):

                if (i, j - coins[i]) in dp and dp[i, j-coins[i]] != -1:
                    if dp[i+1, j] == -1:
                        dp[i, j] = 1 + dp[i, j-coins[i]]
                    else:
                        dp[i, j] = min(1 + dp[i, j-coins[i]], dp[i+1, j])
                else:
                    dp[i, j] = dp[i+1, j]
        
        return dp[0, amount]
