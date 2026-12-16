class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans=0
        data={}
        l=0
        r=0
        while r<len(s):
            if s[r] in data:
                ans=max(ans,r-l)
                while data[s[r]]>0:
                    data[s[l]]-=1
                    l+=1    
            data[s[r]]=data.get(s[r],0)+1
            r+=1
        ans=max(ans,r-l)
        return ans