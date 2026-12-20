class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        s=f=0
        while f<len(nums):
            s=nums[s]
            f=nums[nums[f]]
            if s==f:
                break
        s=0
        while s!=f:
            s=nums[s]
            f=nums[f] 
        return s