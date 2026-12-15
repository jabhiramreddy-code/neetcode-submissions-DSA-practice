class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = [i for i in range(n+1)]
        rank = [1] * (n+1)

        def find(cur):
            if cur != parent[cur]:
                parent[cur] = find(parent[cur])
            return parent[cur]
        def union(u,v):
            paru,parv = find(u),find(v)
            if paru == parv:
                return False
            
            if rank[paru]<rank[parv]:
                parent[paru] = parv
                rank[parv] += rank[paru]
            else:
                parent[parv] = paru
                rank[paru] += rank[parv]
            return True
        
        for i,j in edges:
            if not union(i,j):
                return [i,j]
        return [-1,-1]
            
        
        