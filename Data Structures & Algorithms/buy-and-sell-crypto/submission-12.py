class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        maxi=0

        for i in range(len(prices)):
            if prices[i]-prices[l]<0:
                l=i
            else:
                maxi=max(maxi, prices[i]-prices[l])
        
        return maxi

       