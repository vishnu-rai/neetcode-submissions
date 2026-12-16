class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            data={}
            for j in range(9):
                t=board[i][j]
                if t in data:
                    return False
                elif t!='.':
                    data[t]=True

        for i in range(9):
            data={}
            for j in range(9):
                t=board[j][i]
                if t in data:
                    return False
                elif t!='.':
                    data[t]=True

        for i in range(9):
            data={}
            r=(i//3)*3
            c=(i%3)*3
            for j in range(r,r+3):
                for k in range(c,c+3):
                    if board[j][k] in data:
                        return False
                    elif board[j][k]!='.':
                        data[board[j][k]]=True

        return True