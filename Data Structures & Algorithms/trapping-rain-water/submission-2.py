class Solution:
    def trap(self, nums: List[int]) -> int:
        l,r=0,1
        n=len(nums)
        m=[0]*n
        t=nums[0]

        for i,val in enumerate(nums):
            t=max(t,val)
            m[i]=t

        t=nums[n-1]
        for i in range(n-1,-1,0-1):
            t=max(nums[i],t)
            m[i]=min(m[i],t)
        
        ans=0
        for i,val in enumerate(nums):
            ans=ans+abs(nums[i]-m[i])

        return ans