class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        def fun(nums, num, vis):
            if len(num)==len(nums):
                print(len(num),"==",len(nums))
                ans.append(num.copy())
                return 
            for i in range (0,len(nums)):
                if vis[i]==False:
                    num.append(nums[i])
                    vis[i]=True
                    fun(nums,num,vis)   
                    vis[i]=False
                    num.pop()
        num=[]
        vis=[False]*len(nums)
        fun(nums,num,vis)
        return ans