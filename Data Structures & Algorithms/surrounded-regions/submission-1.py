class Solution:
    def solve(self, board: List[List[str]]) -> None:
        row, col = len(board),len(board[0])

        def dfs(i,j):
            if (i<0 or j<0 or i == row or j == col or board[i][j] == "X" or board[i][j] == "c"):
                return
            if board[i][j] == "O":
                board[i][j] = "c"
            dfs(i+1,j)
            dfs(i-1,j)
            dfs(i,j+1)
            dfs(i,j-1)
        
        for i in range(col):
            if board[0][i] == "O":
                dfs(0,i)
            if board[row-1][i] == "O":
                dfs(row-1,i)
        for i in range(row):
            if board[i][0] == "O":
                dfs(i,0)
            if board[i][col-1] == "O":
                dfs(i,col-1)
        for i in range(row):
            for j in range(col):
                if board[i][j]=="c":
                    board[i][j] ="O"
                elif board[i][j] == "O":
                    board[i][j] = "X"



        
        