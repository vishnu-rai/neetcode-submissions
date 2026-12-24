class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        tot=0
        dp={}
        for i in nums:
            tot+=i

        def fun(i,s):
            if (i,s) in dp:
                return dp[(i,s)]
            if tot-s==s:
                dp[(i,s)]=True
                return True
            if i==len(nums):
                dp[(i,s)]=False
                return False
            dp[(i,s)]=fun(i+1,s) or fun(i+1,s+nums[i])
            return dp[(i,s)]

        return fun(0,0)