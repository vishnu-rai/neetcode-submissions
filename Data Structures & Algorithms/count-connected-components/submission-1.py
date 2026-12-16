class Solution:
    def countComponents(self, num: int, edg: List[List[int]]) -> int:
        adj=[[] for _ in range(num)]
        for i,j in edg:
            adj[i].append(j)
            adj[j].append(i)

        vis=[0]*num

        def bfs(node,par):
            q=deque()
            q.append((node,par))
            while q:
                for i in range(len(q)):
                    n,p=q.popleft()
                    if vis[n]==1:
                        continue
                    vis[n]=1
                    for j in adj[n]:
                        if j==p:
                            continue
                        q.append((j,n))
        ans=0
        for i in range(num):
            if vis[i]==0:
                bfs(i,-1)
                ans+=1
        return ans

