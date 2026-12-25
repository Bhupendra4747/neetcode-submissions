class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        maxright = 0
        for x in reversed(prices):
            profit = max(profit, maxright - x)
            maxright = max(maxright, x)
        return profit