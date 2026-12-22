class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        if len(nums)<=2:
            return max(nums[0],nums[1])
        dp=[0]*len(nums)
        dp[0]=nums[0]
        dp[1]=nums[1]
        ml=dp[0]
        mr=dp[1]
        ans=max(ml,mr)
        for i in range(2,len(nums)):
            dp[i]=nums[i]+ml
            ml=max(ml,mr)
            mr=max(mr,dp[i])
            ans=max(ans,max(ml,mr))
        return ans