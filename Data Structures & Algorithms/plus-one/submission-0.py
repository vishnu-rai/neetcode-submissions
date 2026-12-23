class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n=0
        for d in digits:
            n=n*10+d
        n+=1
        ans=[]
        while n>0:
            r=n%10
            ans.append(r)
            n=n//10
        ans.reverse()
        return ans