class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        visited = set()
        adj = {i:[] for i in range(len(edges)+1)}
        def dfs(cur, parent, visited, adj):
            if cur in visited:
                return False
            visited.add(cur)
            for i in adj[cur]:
                if i == parent:
                    continue
                if not dfs(i,cur, visited,adj):
                    return False
            return True
        for i,j in edges:
            adj[i].append(j)
            adj[j].append(i)
            if i not in visited or j not in visited:
                visited.add(i)
                visited.add(j)
            else:
                v  = set()
                if not dfs(i,-1,v,adj):
                    return [i,j]
            
        return [-1,-1]