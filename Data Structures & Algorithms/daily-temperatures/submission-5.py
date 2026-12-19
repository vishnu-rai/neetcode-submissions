class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        ans=[0]*len(temperatures)

        for i,t in enumerate(temperatures):
            if len(stack)==0:
                stack.append(i)
            else:
                pos=stack[-1]
                temp=temperatures[pos]
                while t>temp:
                    ans[pos]=i-pos
                    stack.pop()
                    if len(stack)==0:
                        break
                    pos=stack[-1]
                    temp=temperatures[pos]
                stack.append(i)

        return ans