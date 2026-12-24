class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        adj = { i:[] for i in range(len(points))}

        for i in range(n):
            x1,y1 = points[i]
            for j in range(i+1,n):
                x2,y2 = points[j]
                dis = abs(x1-x2) + abs(y1-y2)
                adj[i].append([dis,j])
                adj[j].append([dis,i])

        res = 0
        visited = set()
        heap = [[0,0]]
        while len(visited) < n:
            cost, i = heapq.heappop(heap)
            if i in visited:
                continue
            res += cost
            visited.add(i)
            
            for dis,j in adj[i]:
                if j not in visited:
                    heapq.heappush(heap,[dis,j])
        return res

        