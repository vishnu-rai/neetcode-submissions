class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        temp=[]

        def fun(i):
            if i==len(nums):
                ans.append(temp.copy())
                return
            temp.append(nums[i])
            fun(i+1)
            temp.pop()
            fun(i+1)
            return

        fun(0)
        return ans