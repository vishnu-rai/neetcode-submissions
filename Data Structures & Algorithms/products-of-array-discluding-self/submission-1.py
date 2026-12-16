class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        c=0
        prod=1
        for i in nums:
            if i==0:
                c+=1
            else:
                prod=prod*i
        if c>1:
            return [0]*len(nums)
        if c==1:
            ans=[]
            for i in nums:
                if i==0:
                    ans.append(prod)
                else:
                    ans.append(0)
            return ans
        ans = []
        for i in nums:
            ans.append(prod//i)
        return ans