class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1=len(text1)+1
        n2=len(text2)+1

        data=[[0]*n2 for _ in range(n1)]

        for i in range(1,n1):
            for j in range(1,n2):
                if text1[i-1]==text2[j-1]:
                    data[i][j] = 1+data[i-1][j-1]
                else:
                    data[i][j]=max(data[i-1][j],data[i][j-1])

        return data[n1-1][n2-1]