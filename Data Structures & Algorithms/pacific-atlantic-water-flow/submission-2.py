from collections import deque

class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        row = len(grid)
        col = len(grid[0])

        dir=[(1,0),(-1,0),(0,1),(0,-1)]

        pac=[[False]*col for _ in range(row)]
        atn=[[False]*col for _ in range(row)]
        pque=deque()
        aque=deque()

        for i in range(col):
            pac[0][i]=True
            pque.append((0,i))
        for i in range(row):
            pac[i][0]=True
            pque.append((i,0))

        for i in range(col):
            atn[row-1][i]=True
            aque.append((row-1,i))
        for i in range(row):
            atn[i][col-1]=True
            aque.append((i,col-1))

        while pque:
            i,j=pque.popleft()
            for r,c in dir:
                nr,nc=r+i,c+j
                if nr>=0 and nr<row and nc>=0 and nc<col and pac[nr][nc]==False and grid[nr][nc]>=grid[i][j]:
                    pac[nr][nc]=True
                    pque.append((nr,nc))

        while aque:
            i,j=aque.popleft()
            for r,c in dir:
                nr,nc=r+i,c+j
                if nr>=0 and nr<row and nc>=0 and nc<col and atn[nr][nc]==False and grid[nr][nc]>=grid[i][j]:
                    atn[nr][nc]=True
                    aque.append((nr,nc))

        ans = []

        for i in range(row):
            for j in range(col):
                if pac[i][j] and atn[i][j]:
                    ans.append([i,j])
        return ans