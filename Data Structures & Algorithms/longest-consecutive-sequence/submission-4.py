class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ans=0
        data=set(nums)
        m=0

        for n in nums:
            if n-1 not in data:
                m=1
                while n+m in  data:
                    m+=1
                ans=max(ans,m)

        return ans