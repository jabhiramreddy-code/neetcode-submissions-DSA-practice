class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        chess = [["."]*n for i in range(n)]
        col = set()
        posDig = set()
        negDig = set()


        def dfs(r):
            if r == n:
                copy = ["".join(i) for i in chess]
                res.append(copy)
                return
            
            for c in range(n):
                if c in col or c + r in posDig or c - r in negDig:
                    continue;
                col.add(c)
                posDig.add(c+r)
                negDig.add(c-r)
                chess[r][c] = "Q"
                dfs(r+1)
                col.remove(c)
                posDig.remove(c+r)
                negDig.remove(c-r)
                chess[r][c] = "."
        dfs(0)
        return res
            

            
        
        
        