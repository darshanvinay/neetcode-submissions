class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        r=l+1
        maxi= 0
        for i in range(len(prices)-1):            
            if prices[l]>prices[r]:
                l=r
                r+=1
            else:
                maxi= max(maxi, (prices[r]-prices[l]))
                r+=1
        return maxi
