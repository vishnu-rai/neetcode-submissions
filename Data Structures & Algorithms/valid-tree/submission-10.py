from collections import defaultdict,deque
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n==1 and len(edges)==0:
            return True
        if len(edges)>=n:
            return False

        data=defaultdict(list)
        vis=[False]*n
        que=deque()

        for i,j in edges:
            data[i].append(j)
            data[j].append(i)

        que.append(0)
        
        while que:
            t=que.popleft()
            for i in data[t]:
                if not vis[i]:
                    que.append(i)
                    vis[i]=True
        
        for b in vis:
            if not b:
                return False
        return True