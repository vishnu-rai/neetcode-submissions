class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row=len(board)
        col=len(board[0])
        vis = [[False for _ in range(col)] for _ in range(row)]
        ans = False

        def fun(i,j,idx):
            if idx==len(word):
                return True
            if i < 0 or j < 0 or i >= row or j >= col or vis[i][j]==True:
                return False
            if board[i][j]==word[idx]:
                vis[i][j]=True
                found = fun(i+1,j,idx+1) or fun(i,j+1,idx+1) or fun(i-1,j,idx+1) or fun(i,j-1,idx+1)
                vis[i][j]=False
                return found
            else:
                return False

        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == word[0]:
                    ans = ans or fun(i,j,0)
        return ans