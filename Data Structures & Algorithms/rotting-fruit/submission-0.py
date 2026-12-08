class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        q = deque([])
        one = 0
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 2:
                    q.append((i,j))
                elif grid[i][j] == 1:
                    one += 1
        ans = -1 if len(q)>0 else 0
        while q:
            l = len(q)
            print(q)
            for i in range(l):
                r,c = q.popleft()
                for x,y in [(1,0),(-1,0),(0,1),(0,-1)]:
                    tempx,tempy = r+x,c+y
                    if 0 <= tempx < row and 0 <= tempy < col and grid[tempx][tempy]==1:
                        grid[tempx][tempy] = 2
                        q.append((tempx,tempy))
                        one -=1
            ans += 1
        print(ans)
        if not one:
            return ans
        return -1
