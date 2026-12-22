class Solution:
    def jump(self, nums: List[int]) -> int:
        n=len(nums)
        step=0
        l=r=0
        while r<n-1:
            f=0
            for i in range(l,r+1):
                f=max(f,i+nums[i])
            l=r+1
            r=f
            step+=1
        return step