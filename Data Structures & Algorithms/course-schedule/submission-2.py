class Solution:
    def canFinish(self, num: int, pre: List[List[int]]) -> bool:
        adj=[[] for _ in range(num)]
        for i,j in pre:
            adj[j].append(i)
        vis=[0 for i in range(num)]

        def dfs(i):
            if vis[i]==2:
                return True
            a=True
            for j in adj[i]:
                if vis[j]==1:
                    return False
                vis[j]=1
                a=a and dfs(j)
                vis[j]=0
            return a

        for i in range(num):
            if len(adj[i])==0:
                vis[i]=2
                continue
            if vis[i]==0:
                vis[i]=1
                t= dfs(i)
                if t==False:
                    return False
                else:
                    vis[i]=2
        return True