class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        vis=[[False]*col for _ in range(row)]
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        ans=0

        def bfs(r,c):
            q=deque()
            q.append((r,c))
            vis[r][c]=True
            l=0

            while q:
                l=l+1
                rw,cl = q.popleft()
                for i,j in directions:
                    nr=rw+i
                    nc=cl+j
                    if nr>=0 and nr<row and nc>=0 and nc<col and grid[nr][nc]==1 and vis[nr][nc]==False:
                        vis[nr][nc]=True
                        q.append((nr,nc))
            return l

        for i in range(row):
            for j in range(col):
                if vis[i][j] == False and grid[i][j]==1:
                    ans=max(ans,bfs(i,j))
        return ans
        