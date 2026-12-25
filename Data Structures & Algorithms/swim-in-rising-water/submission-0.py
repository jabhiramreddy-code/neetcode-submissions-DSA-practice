class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:

        visited = set()
        N = len(grid)
        minH = [[grid[0][0],0,0]]
        direction = [[0,1],[0,-1],[1,0],[-1,0]]

        visited.add((0,0))
        while minH:
            t,r,c = heapq.heappop(minH)
            if r == N-1 and c == N-1:
                return t
            for dr,dc in direction:
                neiR,neiC = r+dr,c+dc
                if (neiR<0 or neiC<0 or neiR>=N or neiC>=N or (neiR,neiC) in visited):
                    continue;
                visited.add((neiR,neiC))
                heapq.heappush(minH,[max(t,grid[neiR][neiC]),neiR,neiC])
        return -1
