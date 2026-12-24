class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''
        how we will proceed:-
        if the value of i is smallest then we will buy the stock and
        sell it on next largest value of i
        if the valuer of initial i is largest then we will move to the next index
        '''
        profit = 0
        for i in range(1,len(prices)):
            if prices[i]> prices[i-1]:
                profit += (prices[i]-prices[i-1])

        return profit            
        