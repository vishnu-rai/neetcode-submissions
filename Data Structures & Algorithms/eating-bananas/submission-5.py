class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        l=1
        r=piles[len(piles)-1]
        m=0
        ans=1000000000
        while l<=r:
            m=l+((r-l)//2)
            s=0
            for i in piles:
                s=s+(math.ceil(i/m))
            if s > h:
                l=m+1
            else:
                r=m-1
                ans=min(ans,m)
        return ans