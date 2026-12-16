class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isAlNum(ch:str)->bool:
            return ('a'<=ch<='z') or ('A'<=ch<='Z') or ('0'<=ch<='9')

        l=0
        r=len(s)-1
        while l<r:
            while l<r and not isAlNum(s[l]):
                l+=1
            while l<r and not isAlNum(s[r]):
                r-=1
            if s[l].lower()!=s[r].lower():
                return False
            l+=1
            r-=1
        return True