class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        data={}
        for c in s:
            if c not in data:
                data[c]=1
            else:
                data[c]+=1
        for c in t:
            if c not in data or data[c]<1:
                return False
            else:
                data[c]-=1

        for k,v in data.items():
            if v>0:
                return False
        return True