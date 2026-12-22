class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        row=len(board)
        col=len(board[0])
        d=[(0,1),(0,-1),(1,0),(-1,0)]

        def check(r,c,i,ch):
            if board[r][c]!=word[i] or ch[r][c]==1:
                return False
            if i==len(word)-1 and board[r][c]==word[i]:
                return True
            ch[r][c]=1
            f=False
            for dr,dc in d:
                nr,nc=r+dr,c+dc
                if 0<=nr<row and 0<=nc<col:
                    t=check(nr,nc,i+1,ch)
                    f=f or t
            ch[r][c]=0
            return f

        ans=False
        for i in range(row):
            for j in range(col):
                if board[i][j]==word[0]:
                    ch=[[0]*col for _ in range(row)]
                    ans=check(i,j,0,ch)
                    if ans:
                        return ans
        return ans


