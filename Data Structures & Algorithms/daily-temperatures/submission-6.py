class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        ans=[0]*len(temperatures)

        for i,t in enumerate(temperatures):
            while stack and t>temperatures[stack[-1]]:
                pos = stack.pop()
                ans[pos]=i-pos
            stack.append(i)

        return ans