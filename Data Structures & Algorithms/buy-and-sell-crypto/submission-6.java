class Solution {
    public int maxProfit(int[] prices) {
        int seen_min = prices[0];
        int max_profit = 0;
        for(int i = 0; i < prices.length; i++){
            if(prices[i] < seen_min){
                seen_min = prices[i];
            }
            else{
                max_profit = Math.max(max_profit, prices[i] - seen_min);

            }


            
        }
        return max_profit;

    }
}
