class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n=len(nums)
        last_pos=n-1
        ans=True
        for i in range(n-1,-1,-1):
            if nums[i]+i>=last_pos:
                last_pos=i
        if last_pos==0:
            return True
        return False