class Solution {
    public int maxProfit(int[] prices) {
        int seen_min = prices[0];
        int max_profit = 0;
        for(int i = 0; i < prices.length; i++){
            if(prices[i] < seen_min){
                seen_min = prices[i];
            }
            else{
                int profit = prices[i] - seen_min;
                if(profit > max_profit){
                    max_profit = profit;
                }

            }


            
        }
        return max_profit;

    }
}
