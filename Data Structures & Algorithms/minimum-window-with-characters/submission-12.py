class Solution:
    def minWindow(self, s: str, t: str) -> str:
        data={}
        
        if s==t:
            return t
        
        for ch in t:
            data[ch]=data.get(ch,0)-1
        
        l=r=0
        best_l=best_r=-1
        ans=""
        need=len(data)
        have=0
        size=float('inf')
        while r<len(s):
            data[s[r]]=data.get(s[r],0)+1
            if data[s[r]]==0:
                have+=1
            while have==need:
                if (r-l+1)<size:
                    size=r-l+1
                    best_l,best_r = l,r
                data[s[l]]=data.get(s[l],0)-1
                if data[s[l]]<0:
                    have-=1
                l+=1
            r+=1
        return s[best_l:best_r+1]