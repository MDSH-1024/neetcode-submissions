class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        seen_min = prices[0]
        profit_max = 0
        for i in prices:
            if i < seen_min:
                seen_min = i
            else:
                profit_max = max(i - seen_min, profit_max)
        

        return profit_max