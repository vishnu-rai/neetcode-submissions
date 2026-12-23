class Solution:
    def largestRectangleArea(self, nums: List[int]) -> int:
        n=len(nums)
        left=[-1]*n
        right=[n]*n

        stack=[]
        for i,val in enumerate(nums):
            while stack and val<=stack[-1][0]:
                stack.pop()
            if stack:
                left[i]=stack[-1][1]
            stack.append((val,i))

        stack=[]
        for i in range(n-1,-1,-1):
            while stack and nums[i]<=stack[-1][0]:
                stack.pop()
            if stack:
                right[i]=stack[-1][1]
            stack.append((nums[i],i))
        
        ans=0
        for i in range(n):
            ans=max(ans,(right[i]-left[i]-1)*nums[i])
        return ans