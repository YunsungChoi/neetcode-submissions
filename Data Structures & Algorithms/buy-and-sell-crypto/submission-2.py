class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowP = prices[0]
        maxP = 0
        for price in prices[1:]:
            lowP = min(lowP, price)
            maxP = max(maxP, price-lowP)

        return maxP
