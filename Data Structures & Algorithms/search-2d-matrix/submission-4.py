class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m=len(matrix[0])-1
        n=0
        while n< len(matrix):
            if matrix[n][0]<=target<=matrix[n][m]:
                l=0
                r=m
                while l<=r:
                    i= (l+r)//2
                    if matrix[n][i]> target:
                        r=i-1
                    elif matrix[n][i]< target:
                        l=i+1
                    elif matrix[n][i]== target:
                        return True
                return False
            else:
                n+=1
        return False

        