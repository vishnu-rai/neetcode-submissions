class Solution:
    def validTree(self, num: int, edg: List[List[int]]) -> bool:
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
                    n,p = q.popleft()
                    if vis[n]==1:
                        return False
                    vis[n]=1
                    for j in adj[n]:
                        if j==p:
                            continue
                        q.append((j,n))
            return True
        
        ans=bfs(0,-1)
        for i in vis:
            if i==0:
                return False
        return ans

