class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp=[float('inf')]*(amount+1)
        dp[0]=0
        if amount==0:
            return 0
        m=0
        for i in range(1,amount+1):
            for c in coins:
                if i>=c and dp[i-c]!=float('inf'):
                    dp[i]=min(dp[i],dp[i-c]+1)
        if dp[amount]==float('inf'):
            return -1
        return dp[amount]