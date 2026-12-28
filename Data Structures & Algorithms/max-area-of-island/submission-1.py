from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        ans=0
        dir=[(1,0),(0,1),(-1,0),(0,-1)]
        vis=[[False]*col for _ in range(row)]
        que=deque()

        for i in range(row):
            for j in range(col):
                temp=0
                if grid[i][j]==1 and vis[i][j]==False:
                    que.append((i,j))
                    vis[i][j]=True
                    temp+=1
            
                while que:
                    r,c=que.popleft()
                    for t1,t2 in dir:
                        nr=r+t1
                        nc=c+t2
                        if nr>=0 and nr<row and nc>=0 and nc<col and grid[nr][nc]==1 and vis[nr][nc]==False:
                            que.append((nr,nc))
                            vis[nr][nc]=1
                            temp+=1
                    
                ans=max(ans,temp)
        
        return ans