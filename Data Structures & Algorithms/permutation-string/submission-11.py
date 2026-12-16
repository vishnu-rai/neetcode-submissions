class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        d1={}
        d2={}
        def check():
            flag=True
            for k,v in d1.items():
                if v != d2.get(k,0):
                    flag=False
                    break
            return flag

        for c in s1:
            d1[c]=d1.get(c,0)+1

        if len(s2)<len(s1):
            return False
        
        l=0
        r=len(s1)-1
        for i in range(len(s1)):
            d2[s2[i]]=d2.get(s2[i],0)+1
        
        while r<len(s2)-1:
            if check()==True:
                return True
            d2[s2[l]]-=1
            l+=1
            r+=1
            d2[s2[r]]=d2.get(s2[r],0)+1

        return check()
