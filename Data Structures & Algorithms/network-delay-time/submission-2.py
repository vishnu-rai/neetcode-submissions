class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        data = {}
        for i in range(n+1):
            data[i]=[]
        for a,b,c in times:
            data[a].append((b,c))
        
        ans=[float('inf')]*(n+1)
        ans[k]=0

        q=deque()
        q.append(k)

        while q:
            t=q.popleft()
            for i,j in data[t]:
                if j+ans[t]<ans[i]:
                    ans[i]=min(ans[i],j+ans[t])
                    q.append(i)

        a=0
        for i in range(1,n+1,1):
            if ans[i]==float('inf'):
                return -1
            a=max(a,ans[i])

        return a