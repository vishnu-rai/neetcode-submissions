class Solution:
    def validTree(self, num: int, edg: List[List[int]]) -> bool:
        adj=[[] for _ in range(num)]
        for i,j in edg:
            adj[i].append(j)
            adj[j].append(i)
        if num==1 and len(edg)==1:
            return False
        elif num==1:
            return True
        vis=[0]*num

        def dfs(node,par):
            if vis[node]==1:
                return False
            vis[node]=1
            a=True
            for i in adj[node]:
                if i==par:
                    continue
                a=a and dfs(i,node)
            return a 
        
        ans=dfs(0,-1)
        for i in vis:
            if i==0:
                return False
        return ans
