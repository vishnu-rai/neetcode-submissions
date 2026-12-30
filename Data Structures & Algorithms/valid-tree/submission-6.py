from collections import defaultdict,deque
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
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
            vis[t]=True
            for i in data[t]:
                if not vis[i]:
                    que.append(i)
        
        for b in vis:
            if not b:
                return False
        return True