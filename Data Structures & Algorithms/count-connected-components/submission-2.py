class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [i for i in range(n)]
        rank = [1 for i in range(n)]
        def union(i,j):


            def find(i):
                res = i

                while res != parent[res]:
                    parent[i]=parent[parent[res]]
                    res = parent[i]
                return res
            
            pari , parj = find(i), find(j)

            if pari == parj:
                return 0
            
            if rank[pari] < rank[parj]:
                parent[pari] = parj  # ✅ Use pari
                rank[parj] += rank[pari]  # ✅ Use pari, parj
            else:
                parent[parj] = pari  # ✅ Use parj
                rank[pari] += rank[parj]  # ✅ Use pari, parj
            return 1
        res = n
        for u,v in edges:
            res -= union(u,v)
        return res

        