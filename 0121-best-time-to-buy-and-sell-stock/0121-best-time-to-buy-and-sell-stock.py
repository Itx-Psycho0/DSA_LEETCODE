class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy = float("inf")
        profit = 0
        for price in prices:
            if buy > price:
                buy = price
            else:
                if profit < (price - buy):
                    profit = price-buy
        return profit