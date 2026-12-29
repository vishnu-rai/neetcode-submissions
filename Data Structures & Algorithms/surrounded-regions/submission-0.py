from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        row=len(board)
        col=len(board[0])

        idxs=set()
        dir=[(1,0),(-1,0),(0,1),(0,-1)]
        que=deque()

        for i in range(row):
            for j in range(col):
                if board[i][j]=='O' and (i==0 or i==row-1 or j==0 or j==col-1):  
                    que.append((i,j))
                    idxs.add((i,j))

        while que:
            r,c=que.popleft()
            for i,j in dir:
                nr=r+i
                nc=c+j
                if nr>=0 and nr<row and nc>=0 and nc<col and board[nr][nc]=='O' and (nr,nc) not in idxs:
                    que.append((nr,nc))
                    idxs.add((nr,nc))

        for i in range(row):
            for j in range(col):
                if (i,j) not in idxs:
                    board[i][j]='X'