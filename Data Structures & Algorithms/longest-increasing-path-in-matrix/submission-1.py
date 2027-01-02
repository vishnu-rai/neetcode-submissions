class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        row=len(matrix)
        col=len(matrix[0])

        data=[[1]*col for _ in range(row)]
        dir=[(0,1),(0,-1),(1,0),(-1,0)]

        def fun(r,c):
            if data[r][c]>1:
                return data[r][c]
            
            for i,j in dir:
                nr,nc=i+r,j+c
                if nr>=0 and nr<row and nc>=0 and nc<col and matrix[nr][nc]>matrix[r][c]:
                    data[r][c]=max(data[r][c],1+fun(nr,nc))
                elif nr>=0 and nr<row and nc>=0 and nc<col and matrix[nr][nc]<=matrix[r][c]:
                    data[r][c]=max(data[r][c],1)
            return data[r][c]

        ans=0
        for i in range(row):
            for j in range(col):
                ans=max(ans,fun(i,j))
        return ans
        
