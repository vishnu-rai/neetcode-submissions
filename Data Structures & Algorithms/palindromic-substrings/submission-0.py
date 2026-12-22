class Solution:
    def countSubstrings(self, s: str) -> int:
        n=len(s)
        if n<=1:
            return 1

        ans=0
        
        def expand(l,r):
            cnt=0
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
                cnt+=1
            return cnt

        for i in range(n):
            ans=ans+expand(i,i)+expand(i,i+1)
        return ans
