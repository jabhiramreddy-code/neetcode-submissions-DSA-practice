class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = {i:set() for i in range(n)}
        for i,j in edges:
            adj[i].add(j)
            adj[j].add(i)
            
        visited = set()
        q = deque([(0,-1)])
        visited.add(0)
        # nodes = 1
        while q:
            temp,per = q.popleft()
            for i in adj[temp]:
                if per == i:
                    continue
                if i in visited:
                    return False
                visited.add(i)
                q.append((i,temp))
        return True if len(visited) == n else False

        