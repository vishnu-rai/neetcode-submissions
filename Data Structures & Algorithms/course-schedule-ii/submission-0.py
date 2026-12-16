class Solution:
    def findOrder(self, num: int, pre: List[List[int]]) -> List[int]:
        adj=[[] for _ in range(num)]
        for i,j in pre:
            adj[i].append(j)
        vis=[0]*num

        ans = []

        def dfs(i):
            if vis[i]==2:
                return True
            a=True
            for j in adj[i]:
                if vis[j]==1:
                    return False
                vis[j]=1
                a= a and dfs(j)
                if a==True and j not in ans:
                    ans.append(j)
                vis[j]=0
            return a
        
        for i in range(num):
            if len(adj[i])==0:
                ans.append(i)
                vis[i]=2
        for i in range(num):
            t=True
            if vis[i]==0:
                t=dfs(i)
                if t==False:
                    return []
                else:
                    vis[i]=2
                    if i not in ans:
                        ans.append(i)
        return ans



