class Solution:
    def myPow(self, x: float, n: int) -> float:
        flag= True if n>0 else False
        n=abs(n)
        if n==0:
            return 1
        dp={}

        def fun(n):
            if n==1:
                return x
            if n in dp:
                return dp[n]
            c=0
            if n%2==1:
                c=1
            dp[n//2]=fun(n//2)
            dp[n]=dp[n//2]*dp[n//2]
            if c==1:
                dp[n]=dp[n]*x
            return dp[n]

        ans=fun(n)
        if flag:        
            return ans
        else:
            return 1/ans
            