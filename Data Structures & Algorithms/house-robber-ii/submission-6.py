class Solution:
    def rob(self, nums: List[int]) -> int:

        n=len(nums)
        if n==1:
            return nums[0]

        dp={}

        def dfs(i,nu):
            if i>=len(nu):
                return 0
            if i in dp:
                return dp[i]
            dp[i]=max(nu[i]+dfs(i+2,nu),dfs(i+1,nu))
            return dp[i]

        a=dfs(0,nums[0:n-1])

        dp={}
        b=dfs(0,nums[1:n])
        
        return max(a,b)