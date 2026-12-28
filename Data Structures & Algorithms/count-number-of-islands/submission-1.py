class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dir=[(0,1),(0,-1),(1,0),(-1,0)]
        row=len(grid)
        col=len(grid[0])
        data=[[0]*col for _ in range(row) ]
        ans=0

        def fun(i,j):
            if data[i][j]==0:
                data[i][j]=1
            for r,c in dir:
                nr=i+r
                nc=j+c
                if nr>=0 and nr<row and nc>=0 and nc<col and data[nr][nc]!=1 and grid[nr][nc]=='1':
                    fun(nr,nc)

            return 

        for k in range(row):
            for l in range(col):
                if grid[k][l]=='1' and data[k][l]==0:
                    data[k][l]=1
                    ans+=1
                    fun(k,l)
        return ans
