class Solution:
    def isPalindrome(self, s: str) -> bool:
        w=""
        for c in s:
            if c >='a' and c<='z':
                w+=c
            elif c>='A' and c<='Z':
                w+=c.lower()
            elif c>='0' and c<='9':
                w+=c
        l=0
        r=len(w)-1
        print(w)
        while l<=r:
            if w[l]!=w[r]:
                return False
            l+=1
            r-=1
        return True