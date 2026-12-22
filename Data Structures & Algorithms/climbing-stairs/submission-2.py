class Solution:
    def climbStairs(self, n: int) -> int:
        a=1
        b=2
        if n<=2:
            return n
        ans=0
        for i in range(n-2):
            ans=a+b
            a=b
            b=ans
        return ans
            