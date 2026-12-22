import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        if n==0:
            return len(tasks)
        data={}
        for ch in tasks:
            data[ch]=data.get(ch,0)+1
        
        heap=[]
        for key,cnt in data.items():
            heapq.heappush(heap,(-1*cnt,key))
        
        queue=deque()
        cc=0
        while heap or queue:
            cc+=1
            if heap:
                cnt,task= heapq.heappop(heap)
                cnt+=1
                if cnt<0:
                    queue.append((cc+n,task))
                data[task]-=1
            if queue:
                nc,task=queue[0]
                if cc>=nc and data[task]>0:
                    heapq.heappush(heap,(-1*data[task],task))
                    queue.popleft()
        return cc
