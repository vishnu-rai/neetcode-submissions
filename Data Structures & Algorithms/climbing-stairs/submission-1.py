class Solution:
    def climbStairs(self, n: int) -> int:
        ans = []
        if n<=2:
            return n
        ans.append(1)
        ans.append(2)
        for i in range(2,n):
            s=ans[i-1]+ans[i-2]
            ans.append(s)
        return ans[n-1]