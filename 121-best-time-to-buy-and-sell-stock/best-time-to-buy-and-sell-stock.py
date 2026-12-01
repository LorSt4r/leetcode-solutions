class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l = 0
        maxProfit = 0
        for i in range(len(prices)):
            r = i
            if prices[r] < prices[l]:                    
                l = r
            else:
                maxProfit = max(prices[r] - prices[l],maxProfit)
        return maxProfit