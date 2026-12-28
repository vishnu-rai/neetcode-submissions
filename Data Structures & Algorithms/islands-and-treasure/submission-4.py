from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        row = len(grid)
        col = len(grid[0])

        dir = [(1,0),(-1,0),(0,1),(0,-1)]
        que=deque()

        for i in range(row):
            for j in range(col):
                if grid[i][j]==0:
                    que.append((i,j))

        while que:
            r,c=que.popleft()
            for i,j in dir:
                nr=r+i
                nc=c+j
                if nr>=0 and nc>=0 and nr<row and nc<col and grid[nr][nc]!=-1:
                    if grid[nr][nc]>grid[r][c]+1:
                        grid[nr][nc]=1+grid[r][c]
                        que.append((nr,nc))