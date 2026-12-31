class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=0
        r=len(heights)-1
        maxarea=0
        

        while l<=r:
            area= min(heights[l], heights[r]) * (r-l)
            if heights[l]>=heights[r]:
                r-=1
            elif heights[r]>=heights[l]:
                l+=1
            maxarea=max(area, maxarea)

        return maxarea