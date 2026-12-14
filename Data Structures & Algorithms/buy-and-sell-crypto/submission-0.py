class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        seen_min = prices[0]
        profit_max = 0
        for i in prices:
            if i < seen_min:
                seen_min = i
            else:
                if i - seen_min > profit_max:
                    profit_max = i - seen_min
        

        return profit_max



        