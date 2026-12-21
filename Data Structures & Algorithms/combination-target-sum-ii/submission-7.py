class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        nums=sorted(nums)
        temp=[]
        ans=[]

        def su(i,s):
            if s==target:
                ans.append(temp.copy())
                return
            if i>=len(nums) or s>target:
                return
            temp.append(nums[i])
            su(i+1,s+nums[i])
            temp.pop()
            while i+1<len(nums) and nums[i]==nums[i+1]:
                i+=1
            su(i+1,s)
            return 

        su(0,0)
        return ans