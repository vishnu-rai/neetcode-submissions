class Solution:
    def numDecodings(self, s: str) -> int:
        data={}
        c=1
        for ch in range(ord('A'),ord('Z')+1):
            data[str(c)]=chr(ch)
            c+=1

        n=len(s)
        dp=[0]*n
        for i,ch in enumerate(s):
            if i==0:
                if ch=='0':
                    return 0
                dp[i]=1
                continue
            if ch=='0' and s[i-1]+ch not in data:
                return 0
            if ch=='0' and s[i-1]+ch in data:
                dp[i]=dp[i-2] if i>=2 else 1
                continue
            if ch in data:
                dp[i]=dp[i-1]
            if s[i-1]+ch in data:
                t= dp[i-2] if i>=2 else 1
                dp[i]=dp[i-1]+t

        return dp[n-1]