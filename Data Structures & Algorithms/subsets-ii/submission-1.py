class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        temp=[]
        nums.sort()
        print(nums)
        def fun(i):
            if i==len(nums):
                ans.append(temp.copy())
                return
            temp.append(nums[i])
            fun(i+1)
            while i+1<len(nums) and nums[i]==nums[i+1]:
                i+=1
            temp.pop()
            fun(i+1)
            return
        fun(0)
        return ans