import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        data={}
        ans=[]
        max_heap=[]
        l=0
        u=0

        for r,val in enumerate(nums):
            data[val]=data.get(val,0)+1
            if data[val]==1:
                heapq.heappush(max_heap,-val)
            if r-l+1==k:
                ans.append(-max_heap[0])
                data[nums[l]]-=1
                while max_heap and data[-max_heap[0]]==0:
                    -heapq.heappop(max_heap)
                l+=1
        return ans