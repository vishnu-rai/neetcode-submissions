class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp={}
        def fun(l,r):
            if l in dp:
                return dp[l]
            if l==len(s):
                dp[l]=True
                return dp[l]
            ans=False
            while r<len(s):
                if s[l:r+1] in wordDict:
                    ans=ans or fun(r+1,r+1)
                    dp[l]=ans
                    # if ans is True:
                    #     return ans
                r+=1
            dp[l]=ans
            return ans
        
        return fun(0,0)