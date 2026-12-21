class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        temp=[]
        ans=[]

        def su(i,s):
            if i==len(nums) or s>target:
                return
            if s==target:
                ans.append(temp.copy())
                return
            temp.append(nums[i])
            s+=nums[i]
            su(i,s)
            temp.pop()
            s-=nums[i]
            su(i+1,s)
            return 

        su(0,0)
        return ans
