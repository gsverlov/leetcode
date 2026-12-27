# Best Time to Buy and Sell Stock
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        dp = {}
        dp[len(prices), 0] = 0
        dp[len(prices), 1] = 0
        for i in range(len(prices)+1):
            dp[i, 3] = 0
        for i in range(len(prices)-1, -1, -1):
            for j in range(2):
                if i == len(prices)-1 and j==1:
                    dp[i, j] = prices[i] + dp[i+1, 0]
                if j==1:
                    dp[i, j] = max(prices[i] + dp[i+1, 3], dp[i+1, 1])
                if j==0:
                    dp[i, j] = max(-prices[i] + dp[i+1, 1], dp[i+1, 0])
        return dp[0, 0]
