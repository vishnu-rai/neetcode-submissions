class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans=[]
        temp=[]
        n=len(s)
        
        def palin(l,r):
            while l<=r and s[l] == s[r]:
                l += 1
                r -= 1
            if l<=r:
                return False
            return True

        def part(idx):
            if idx>=n:
                ans.append(temp.copy())
                return
            for i in range(idx,n,1):
                if palin(idx,i):
                    temp.append(s[idx:i+1])
                    part(i+1)
                    temp.pop()


            
        part(0)
        
        return ans
