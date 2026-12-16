class Solution:
    def longestPalindrome(self, s: str) -> str:
        r=s[::-1]
        n=len(s)
        max_len,end_idx = 0,0
        dp = [[0]*(n+1) for _ in range(n+1)]
        for i in range(1,n+1):
            for j in range(1,n+1):
                if s[i-1]==r[j-1]:
                    dp[i][j]=dp[i-1][j-1]+1
                    length=dp[i][j]
                    if i-length==n-j:
                        if length>max_len:
                            max_len=length
                            end_idx=i
                else:
                    dp[i][j]=0
        return s[end_idx-max_len:end_idx]