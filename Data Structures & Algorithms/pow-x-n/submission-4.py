class Solution:
    def myPow(self, x: float, n: int) -> float:
        flag= True if n>0 else False
        n=abs(n)
        if n==0:
            return 1

        def fun(n):
            if n==1:
                return x
            c=0
            if n%2==1:
                c=1
            temp=fun(n//2)
            temp=temp*temp
            if c==1:
                return temp*x
            return temp

        ans=fun(n)
        if flag:        
            return ans
        else:
            return 1/ans
            