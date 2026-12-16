class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        row=len(grid)
        col=len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        q=deque()
        for i in range(row):
            for j in range(col):
                if grid[i][j]==0:
                    q.append((i,j))
        
        while q:
            r,c=q.popleft()
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 2147483647:
                    grid[nr][nc]=grid[r][c]+1
                    q.append((nr,nc))

