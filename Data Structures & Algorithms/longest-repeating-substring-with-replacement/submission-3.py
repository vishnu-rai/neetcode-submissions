class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        data={}
        l,r,m,ans=0,0,0,0

        while r<len(s):
            data[s[r]]=data.get(s[r],0)+1
            m=max(m,data[s[r]])

            while (r-l+1)-m>k:
                data[s[l]]-=1
                l+=1
            ans=max(ans,r-l+1)
            r+=1

        return ans