class Solution:
    def uniquePaths(self, row: int, col: int) -> int:
        data=[[0]*col for _ in range(row)]

        for i in range(row):
            data[i][col-1]=1
        for i in range(col):
            data[row-1][i]=1

        for i in range(row-2,-1,-1):
            for j in range(col-2,-1,-1):
                data[i][j]=data[i+1][j]+data[i][j+1]

        return data[0][0]