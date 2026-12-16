from heapq import heappush, heappop

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        data = {}
        for i in range(n+1):
            data[i]=[]
        for a,b,c in times:
            data[a].append((b,c))
        
        ans=[float('inf')]*(n+1)
        ans[k]=0

        pq=[]
        heappush(pq,(0,k))

        while pq:
            dist,t=heappop(pq)
            if dist>ans[t]:
                continue

            for i,j in data[t]:
                if j+ans[t]<ans[i]:
                    ans[i]=dist+j
                    heappush(pq,(ans[i],i))

        a=0
        for i in range(1,n+1,1):
            if ans[i]==float('inf'):
                return -1
            a=max(a,ans[i])

        return a