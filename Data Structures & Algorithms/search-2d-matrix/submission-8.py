class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l=0
        m=len(matrix)-1
        x=len(matrix[0])-1
        while l<=m:
            n= (l+m)//2
            if matrix[n][0]<=target<= matrix[n][x]:
                w=0
                r=len(matrix[0])-1
                while w<=r:
                    mid= (w+r)//2
                    if matrix[n][mid]>target:
                        r=mid-1
                    elif matrix[n][mid]<target:
                        w=mid+1
                    elif matrix[n][mid]==target:
                        return True
                return False
            elif target> matrix[n][x]:
                l=n+1
            elif target< matrix[n][0]:
                m=n-1
            else:
                return False
        return False
            
            
        