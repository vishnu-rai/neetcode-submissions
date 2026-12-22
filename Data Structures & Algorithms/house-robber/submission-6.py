class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        if len(nums)<=2:
            return max(nums[0],nums[1])
        ml=mr=0
        for i in nums:
            cur=max(mr,ml+i)
            ml=mr
            mr=cur

        return max(ml,mr)