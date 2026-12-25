class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxarea=0
        l=0
        r=len(heights)-1

        while l<r:
            currentarea= min(heights[l],heights[r])* (r-l)
            maxarea= max(maxarea, currentarea)

            if heights[l]>heights[r]:
                r-=1
            else:
                l+=1
        
        return maxarea
        