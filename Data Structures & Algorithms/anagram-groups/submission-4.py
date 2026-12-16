from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data=defaultdict(list)

        for s in strs:
            t="".join(sorted(s))
            data[t].append(s)
        ans=[]
        
        for key,val in data.items():
            ans.append(val)
        return ans