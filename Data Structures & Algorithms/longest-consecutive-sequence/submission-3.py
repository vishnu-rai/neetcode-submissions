class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ans=0
        data={}
        m=0
        
        for n in nums:
            data[n]=1
        for key,val in data.items():
            if data.get(key-1,0)==0:
                m=1
                t=key+1
                while data.get(t,0)>0:
                    m+=1
                    t+=1
                ans=max(ans,m)

        return ans