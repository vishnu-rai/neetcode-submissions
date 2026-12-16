class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        ch = ['','','abc','def','ghi','jkl','mno','pqrs','tuv','wxyz']
        ans=[]
        if not digits:
            return ans
        n=len(digits)
        def fun(s,idx):
            if len(s) == len(digits):
                ans.append(s)
                return
            d=int(digits[idx])
            for j in ch[d]:
                fun(s+j,idx+1)
        fun("",0)
        return ans
                
