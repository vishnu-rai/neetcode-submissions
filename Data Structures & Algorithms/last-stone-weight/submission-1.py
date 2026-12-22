import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap_max=[]
        for s in stones:
            heapq.heappush(heap_max,-1*s)
        
        while len(heap_max)>1:
            y=-1*heapq.heappop(heap_max)
            x=-1*heapq.heappop(heap_max)
            if x==y:
                continue
            heapq.heappush(heap_max,-1*(y-x))
        return -1*heapq.heappop(heap_max) if len(heap_max)==1 else 0