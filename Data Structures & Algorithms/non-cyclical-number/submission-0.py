class Solution:
    def isHappy(self, n: int) -> bool:
        data=set()
        while n!=1 and n not in data:
            data.add(n)
            s=0
            while n>0:
                r=n%10
                s=s+(r**2)
                n=n//10
            n=s
        return n==1
                