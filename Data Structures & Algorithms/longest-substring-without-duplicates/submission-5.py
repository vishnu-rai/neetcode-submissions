class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans=0
        data={}
        l=0
        r=0
        while r<len(s):
            data[s[r]]=data.get(s[r],0)+1

            while data[s[r]]>1:
                data[s[l]]-=1
                l+=1    
            r+=1
            ans=max(ans,r-l)
        return ans