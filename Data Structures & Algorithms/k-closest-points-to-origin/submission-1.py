import heapq,math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap=[]

        for i,(x,y) in enumerate(points):
            d=(x**2)+(y**2)
            heapq.heappush(heap,(d,i))
        
        ans=[]
        for i in range(k):
            d,pos= heapq.heappop(heap)
            ans.append(points[pos])
        return ans