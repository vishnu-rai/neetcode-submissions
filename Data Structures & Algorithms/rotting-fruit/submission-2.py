class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        fresh=0
        q=deque()
        for i in range(row):
            for j in range(col):
                if grid[i][j]==2:
                    q.append((i,j))
                elif grid[i][j]==1:
                    fresh +=1
        if fresh ==0:
            return 0

        min =-1

        while q:
            for _ in range(len(q)):
                r,c=q.popleft()
                for dr,dc in directions:
                    nr=r+dr
                    nc=c+dc
                    if nr>=0 and nr<row and nc>=0 and nc<col and grid[nr][nc]==1:
                        grid[nr][nc]=2
                        fresh-=1
                        q.append((nr,nc))    
            min+=1    
        return min if fresh==0 else -1