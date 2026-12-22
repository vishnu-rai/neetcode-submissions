class Solution:
    def rob(self, nums: List[int]) -> int:

        n=len(nums)
        if n==1:
            return nums[0]
        a=[0]*(n-1)
        b=[0]*(n-1)
        b1=0
        a1=0

        dp={}

        for i in range(1,n):
            a[a1]=nums[i]
            a1+=1
        for i in range(0,n-1):
            b[b1]=nums[i]
            b1+=1
            
        def dfs(i,nu):
            if i>=len(nu):
                return 0
            if i in dp:
                return dp[i]
            dp[i]=max(nu[i]+dfs(i+2,nu),dfs(i+1,nu))
            return dp[i]

        a2=dfs(0,a)
        dp={}
        b2=dfs(0,b)
        return max(a2,b2)