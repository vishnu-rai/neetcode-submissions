class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        ans=0
        for i in range(len(nums)+1):
            ans=ans^i
        for _ in nums:
            ans=ans^_
        return ans