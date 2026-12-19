class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for t in tokens:
            if t == '-':
                b=stack[-1]
                stack.pop()
                a=stack[-1]
                stack.pop()
                s=a-b
                stack.append(s)
            elif t=='+':
                b=stack[-1]
                stack.pop()
                a=stack[-1]
                stack.pop()
                s=a+b
                stack.append(s)
            elif t=='/':
                b=stack[-1]
                stack.pop()
                a=stack[-1]
                stack.pop()
                s=int(a/b)
                stack.append(s)
            elif t=='*':
                b=stack[-1]
                stack.pop()
                a=stack[-1]
                stack.pop()
                s=a*b
                stack.append(s)
            else:
                stack.append(int(t))


        return stack[-1]
