class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        ans=[0]*len(temperatures)

        for i,t in enumerate(temperatures):
            if len(stack)==0:
                stack.append((t,i))
            else:
                (temp,pos)=stack[-1]
                while t>temp:
                    ans[pos]=i-pos
                    stack.pop()
                    if len(stack)==0:
                        break
                    (temp,pos)=stack[-1]
                stack.append((t,i))

        while len(stack)>0:
            (temp,pos)=stack.pop()
            ans[pos]=0
        return ans