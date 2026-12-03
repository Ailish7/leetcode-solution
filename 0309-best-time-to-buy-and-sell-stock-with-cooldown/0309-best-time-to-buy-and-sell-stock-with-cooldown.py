class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = float('inf')
        sell = 0
        prev_sell = 0

        for price in prices:
            prev_buy = buy
            buy = min(buy, price - prev_sell)
            prev_sell, sell = sell, max(sell, price - prev_buy)

        return sell