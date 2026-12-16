class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        m=prices[n-1]
        ans=0
        for i in range(n-1,-1,-1):
            m=max(prices[i],m)
            ans=max(ans,m-prices[i])
        return ans