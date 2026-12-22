class Solution:
    def longestPalindrome(self, s: str) -> str:
        n=len(s)
        if n<=1:
            return s
        if n==2 and s[0]==s[1]:
            return s
        if n==2:
            return s[0]

        ans=""

        for i in range(n):
            #odd len
            l=i-1
            r=i+1
            while l>=0 and r<n and s[l]==s[r]:
                if r-l+1>len(ans):
                    ans=s[l:r+1]
                l-=1
                r+=1
            #even len
            if i<n-1 and s[i]==s[i+1]:
                if 2>len(ans):
                    ans=s[i:i+2]
                l=i-1
                r=i+2
                while l>=0 and r<n and s[l]==s[r]:
                    if r-l+1>len(ans):
                        ans=s[l:r+1]
                    l-=1
                    r+=1
        return ans