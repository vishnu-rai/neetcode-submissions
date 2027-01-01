class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n=len(nums)
        ans=0
        data={}

        def fun(idx,s):
            if idx==n and s==target:
                return 1
            elif idx==n:
                return 0
            if (idx,s) in data:
                return data[(idx,s)]
            data[(idx,s)]= fun(idx+1,s+nums[idx])+fun(idx+1,s-nums[idx])
            return data[(idx,s)]
        
        return fun(0,0)