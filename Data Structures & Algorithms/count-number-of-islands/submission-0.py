class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ans = 0
        row=len(grid)
        col=len(grid[0])
        vis= [[False]*col for _ in range(row)]
        directions = [(1,0),(-1,0),(0,1),(0,-1)]

        def bfs(rw,cl):
            q = deque()
            q.append((rw,cl))
            vis[rw][cl]=True

            while q:
                r,c = q.popleft()
                for dr,dc in directions:
                    nr = r + dr
                    nc = c + dc
                    if nr>=0 and nr<row and nc>=0 and nc<col and vis[nr][nc]==False and grid[nr][nc]=="1":
                        vis[nr][nc] = True
                        q.append((nr,nc))

        for i in range(row):
            for j in range(col):
                if vis[i][j] == False and grid[i][j]=='1':
                    ans=ans+1
                    bfs(i,j)
        return ans