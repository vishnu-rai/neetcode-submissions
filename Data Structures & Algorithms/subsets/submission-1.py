class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans=[]

        def fun(nums,i,temp):
            nonlocal ans
            if i==len(nums):
                ans.append(temp.copy())
                return
            temp.append(nums[i])
            fun(nums,i+1,temp)
            temp.remove(nums[i])
            fun(nums,i+1,temp)
            return
        fun(nums,0,[])
        return ans