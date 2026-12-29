from collections import defaultdict
class Solution:
    def canFinish(self, n: int, pre: List[List[int]]) -> bool:

        data=defaultdict(list)
        vis=[False]*n
        comp=[False]*n

        for a,b in pre:
            data[a].append(b)
        
        for i in range(n):
            if len(data[i])==0:
                comp[i]=True

        def fun(i):
            if comp[i]:
                return True
            vis[i]=True
            ans=True
            for j in data[i]:
                if vis[j]:
                    return False
                ans= ans and fun(j)
                if not ans:
                    comp[i]=ans
                    return ans
            vis[i]=False
            comp[i]=ans
            return ans

        for i in range(n):
            if not fun(i):
                return False
        return True