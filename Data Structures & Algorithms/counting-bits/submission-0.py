class Solution:
    def countBits(self, n: int) -> List[int]:
        ans=[0]*(n+1)
        idx=0
        for i in range(n+1):
            while i:
                i&=(i-1)
                ans[idx]+=1
            idx+=1
        return ans