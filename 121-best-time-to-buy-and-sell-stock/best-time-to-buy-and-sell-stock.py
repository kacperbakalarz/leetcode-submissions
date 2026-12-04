class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        mini = [0 for _ in range(n)]
        profit = [0 for _ in range(n)]
        mini[0] = prices[0]
        profit[0] = 0
        for i in range(1,n):
            mini[i] = min(mini[i-1],prices[i])
            profit[i] = prices[i] - mini[i]
        
        return max(profit)