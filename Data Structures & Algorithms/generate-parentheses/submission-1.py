class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans=[]
        temp=[]
        def fun(o,c):
            if o+c == (2*n):
                ans.append("".join(temp))
                return
            if o>c:
                temp.append(')')
                fun(o,c+1)
                temp.pop()
            if o<n:
                temp.append('(')
                fun(o+1,c)
                temp.pop()
            return
        fun(0,0) 
        return ans