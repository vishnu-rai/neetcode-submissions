from collections import defaultdict
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        ans=[]
        if digits=="":
            return ans
        data = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        temp=[]
        def fun(idx):
            if len(temp)==len(digits):
                ans.append("".join(temp))
                return
            t=digits[idx]
            for i in range(len(data[t])):
                    temp.append(data[t][i])
                    fun(idx+1)
                    temp.pop()
        fun(0)
        return ans
