class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        pairs={')':'(','}':'{',']':'['}
        for c in s:
            if c in pairs:
                if len(stack)==0 or stack[-1]!=pairs[c]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(c)
        if len(stack)==0:
            return True
        return False