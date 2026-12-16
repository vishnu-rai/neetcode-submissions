class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ans=0
        for c in range(ord('A'),ord('Z')+1):
            ch=chr(c)
            if s.find(ch)==-1:
                continue
            m,same,diff,l,r=0,0,0,0,0
            while r<len(s):
                if s[r]==ch:
                    same+=1
                else:
                    diff+=1
                if diff<=k:
                    m=max(m,same+diff)
                while diff>k:
                    if s[l]==ch:
                        same-=1
                    else:
                        diff-=1
                    l+=1
                r+=1
            ans=max(m,ans)
        return ans