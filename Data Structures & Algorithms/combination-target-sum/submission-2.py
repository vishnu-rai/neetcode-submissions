class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        temp=[]
        ans=[]

        def su(i,s):
            if s==target:
                ans.append(temp.copy())
                return
            if i==len(nums) or s>target:
                return
            temp.append(nums[i])
            su(i,s+nums[i])
            temp.pop()
            su(i+1,s)
            return 

        su(0,0)
        return ans
