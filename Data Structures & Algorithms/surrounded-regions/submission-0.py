from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows=len(board)
        cols=len(board[0])
        directions=[(1,0),(0,1),(-1,0),(0,-1)]
        def dfs():
            q=deque()
            for i in range(rows):
                for j in range(cols):
                    if (i==0 or i==rows-1 or j==0 or j==cols-1) and board[i][j]=="O":
                        q.append((i,j))
            while q:
                r,c=q.popleft()
                if board[r][c]=="O":
                    board[r][c]="T"
                    for dr,dc in directions:
                        nr=r+dr
                        nc=c+dc 
                        if 0<=nr<rows and 0<=nc<cols and board[nr][nc]=="O":
                            q.append((nr,nc))
        dfs()
        for i in range(rows):
            for j in range(cols):
                if board[i][j]=="O":
                    board[i][j]="X"
                elif board[i][j]=="T":
                    board[i][j]="O"          
        