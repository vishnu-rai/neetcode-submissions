class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        prev=nums[0]
        ans=prev
        for i in range(1,len(nums)):
            t=max(nums[i],max(nums[i]+prev,nums[i]+nums[i-1]))
            prev=t
            ans=max(t,ans)
        return ans