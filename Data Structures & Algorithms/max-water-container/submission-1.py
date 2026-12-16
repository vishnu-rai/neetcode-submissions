class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        suffix=[0]*n
        prefix=[0]*n
        ans=0
        t=0
        for i in range(n):
            prefix[i]=max(t,heights[i])
            t=max(t,heights[i])
        t=0
        for i in range(n-1,-1,-1):
            suffix[i]=max(t,heights[i])
            t=max(t,heights[i])

        l=0
        r=n-1
        while l<r:
            ans=max(ans,min(prefix[l],suffix[r])*(r-l))
            if prefix[l]<suffix[r]:
                l+=1
            else:
                r-=1
        return ans
        