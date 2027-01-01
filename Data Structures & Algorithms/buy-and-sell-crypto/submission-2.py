class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 2 pointers, buy and sell, sell is always ahead of buy
        # buy will choose the lowest
        # sell will be the highest from buy and on
        # 10,2,3,6,1,4 -> the output will be
        if len(prices) == 1:
            return 0
        buy = 0
        sell = 1
        minBuy = prices[0]
        maxSell = 0
        res = 0
        while buy < len(prices) and sell < len(prices):
            minBuy = min(minBuy, prices[buy])
            profit = prices[sell] - minBuy
            res = max(res, profit)
            buy += 1
            sell += 1
        return res