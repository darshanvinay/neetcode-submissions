class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxi = 0
        l = 0

        for r in range(len(prices)):
            if prices[l] < prices[r]:
                maxi = max(prices[r] - prices[l], maxi)
            else:
                l = r

        return maxi