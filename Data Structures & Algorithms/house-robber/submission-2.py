class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        if n==2:
            return max(nums[0],nums[1])
        money=[0]*n
        money[0]=nums[0]
        money[1]=nums[1]
        m=money[0]
        for i in range(2,n):
            money[i]=nums[i]+m
            m=max(m,money[i-1])
        return max(money[n-1],money[n-2])