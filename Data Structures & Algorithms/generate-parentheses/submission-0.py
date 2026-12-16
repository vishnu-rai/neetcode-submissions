class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans=[]
        def fun(open,close,s):
            if open==close==n:
                ans.append(s)
                return
            if open<n:
                fun(open+1,close,s+'(')
            if close<open:
                fun(open,close+1,s+')')
        fun(0,0,"")
        return ans