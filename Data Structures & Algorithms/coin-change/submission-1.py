class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount==0:
            return 0
        ans=[float('inf')]*(amount+1)
        ans[0]=0
        coins.sort()
        for i in range(1,amount+1,1):
            for c in coins:
                if c<=i:
                    ans[i]=min(ans[i-c]+1,ans[i])
        return -1 if ans[amount]==float('inf') else ans[amount]