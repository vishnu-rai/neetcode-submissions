class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        lmin=lmax=gmax=nums[0]

        for i in range(1,len(nums)):
            c=(nums[i],lmin*nums[i],lmax*nums[i])
            lmin=min(c)
            lmax=max(c)
            gmax=max(gmax,lmax)
        return gmax
