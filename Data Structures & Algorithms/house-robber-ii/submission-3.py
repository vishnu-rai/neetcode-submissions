class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        if len(nums)==2:
            return max(nums[0],nums[1])
        def helper(house:List[int])->int:
            n=len(house)
            if n==0:
                return 0
            if n==1:
                return house[0]
            if n==2:
                return max(house[0],house[1])
            money=[0]*n
            money[0]=house[0]
            money[1]=house[1]
            m=money[0]
            for i in range(2,n):
                money[i]=house[i]+m
                m=max(m,money[i-1])
            return max(money[n-1],money[n-2])

        ans1=helper(nums[1:])
        ans2=helper(nums[:-1])
        return max(ans1,ans2)