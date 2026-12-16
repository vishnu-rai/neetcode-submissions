class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        data={}
        for i in nums:
            if i in data:
                data[i]+=1
            else:
                data[i]=1
        
        sorted_data=dict(sorted(data.items(),key=lambda item: item[1],reverse=True))

        ans=[]
        for key,value in sorted_data.items():
            if k>0:
                ans.append(key)
                k-=1
        return ans