class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        temp=[]
        pos=[0]*len(nums)

        def fun(i):
            if len(temp)==len(nums):
                ans.append(temp.copy())
                return
            for j,val in enumerate(nums):
                if pos[j]==0:
                    temp.append(val)
                    pos[j]=1
                    fun(j+1)
                    temp.pop()
                    pos[j]=0
            return

        fun(0)
        return ans                    
