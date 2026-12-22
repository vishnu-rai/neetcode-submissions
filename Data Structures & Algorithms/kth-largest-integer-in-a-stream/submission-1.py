import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap=nums
        heapq.heapify(self.heap)
        print(self.heap)
        while len(self.heap)>k:
            print(heapq.heappop(self.heap))
        self.pos=k

    def add(self, val: int) -> int:
        heapq.heappush(self.heap,val)
        if len(self.heap)>self.pos:
            heapq.heappop(self.heap)
        return self.heap[0]