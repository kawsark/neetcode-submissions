class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        res = 0
        while r < len(prices):
            d = prices[r] - prices[l]
            if d < 0:
                l = r
            else:
                res = max(res, d)
            r += 1
        
        return res