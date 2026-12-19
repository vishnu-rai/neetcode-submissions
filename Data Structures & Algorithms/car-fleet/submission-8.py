class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        ans=1
        stack=[]
        pairs = sorted(zip(position,speed),reverse = True)
        for pair in pairs:
            time = (target-pair[0])/pair[1]
            while stack and time>stack[-1]:
                ans+=1
                stack.pop()
                stack.append(time)
            if not stack:
                stack.append(time)
        return ans