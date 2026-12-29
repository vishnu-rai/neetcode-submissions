class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        data={}
        for i,ch in enumerate(s):
            data[ch]=max(data.get(ch,0),i)
        
        ans=[]
        
        start=0
        end=data[s[start]]
        c=start
        while start<=end:
            if c==len(s)-1:
                ans.append(end-start+1)
                break
            if c==end:
                ans.append(end-start+1)
                start=end+1
                end=data[s[start]]
                c=start
            else:
                end=max(end,data[s[c]])
                c+=1
        return ans