from collections import defaultdict,deque
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        data=defaultdict(list)

        for a,b in edges:
            data[a].append(b)
            data[b].append(a)

        vis=[False]*n
        ans=0
        que=deque()

        for i in range(n):
            if not vis[i]:
                ans+=1
                que.append(i)
                vis[i]=True

            while que:
                t=que.popleft()
                for j in data[t]:
                    if not vis[j]:
                        que.append(j)
                        vis[j]=True
        return ans