class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 2 pointers, buy and sell, sell is always ahead of buy
        # buy will choose the lowest
        # sell will be the highest from buy and on
        # 10,2,3,6,1,4 -> the output will be
        minBuy = prices[0]
        res = 0
        for price in prices:
            minBuy = min(minBuy, price)
            profit = price - minBuy
            res = max(res, profit)
        return res