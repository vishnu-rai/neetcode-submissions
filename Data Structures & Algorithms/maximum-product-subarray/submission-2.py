class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        lmin=lmax=gmax=nums[0]

        for i in range(1,len(nums)):
            m=lmin
            lmin=min(min(lmin*nums[i],nums[i]),lmax*nums[i])
            lmax=max(max(lmax*nums[i],nums[i]),m*nums[i])
            gmax=max(gmax,lmax)
        return gmax
