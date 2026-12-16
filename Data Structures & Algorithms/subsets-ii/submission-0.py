class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        nums.sort()
        def fun(idx,num):
            ans.append(num.copy());
            for i in range(idx,len(nums)):
                if i>idx and nums[i]==nums[i-1]:
                    continue
                num.append(nums[i])
                fun(i+1,num)
                num.pop()

        fun(0,[])
        return ans