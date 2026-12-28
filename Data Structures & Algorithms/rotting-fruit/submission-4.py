from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row=len(grid)
        col=len(grid[0])

        dir=[(0,1),(0,-1),(1,0),(-1,0)]
        ans=0
        que=deque()
        f=0

        for i in range(row):
            for j in range(col):
                if grid[i][j]==2:
                    que.append((i,j))
                elif grid[i][j]==1:
                    f+=1
        if f==0:
            return 0
        
        while que and f>0:
            n=len(que)
            for _ in range(n):
                r,c = que.popleft()
                for i,j in dir:
                    nr=i+r
                    nc=j+c
                    if nr>=0 and nc>=0 and nr<row and nc<col and grid[nr][nc]==1:
                        grid[nr][nc]=2
                        que.append((nr,nc))
                        f-=1
            ans+=1

        return ans if f==0 else -1