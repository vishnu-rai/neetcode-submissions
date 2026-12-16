class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row=len(matrix)-1
        col=len(matrix[0])-1
        r=0
        left=0
        right=row
        while left<=right:
            m= left + ((right-left)//2)
            if target >= matrix[m][0] and target <=matrix[m][col]:
                r=m
                break
            elif target > matrix[m][col]:
                left=m+1
            elif target<matrix[m][0]:
                right=m-1
        
        left=0
        right=col
        while left<=right:
            m= left + ((right-left)//2)
            if target == matrix[r][m]:
                return True
            elif target > matrix[r][m]:
                left=m+1
            else:
                right=m-1
        return False