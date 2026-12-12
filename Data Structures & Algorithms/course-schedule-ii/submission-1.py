class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = {i:[] for i in range(numCourses)}
        for i,j in prerequisites:
            adj[i].append(j)
        ans = set()
        res= []
        visited = set()
        def dfs(cur):
            if cur in visited:
                return False
            if adj[cur] == []:
                if cur not in ans:
                    res.append(cur)
                    ans.add(cur)
                return True
            
            visited.add(cur)
            for i in adj[cur]:
                if not dfs(i):
                    return False
            visited.remove(cur)
            adj[cur] = []
            if cur not in ans:
                res.append(cur)
                ans.add(cur)
            return True
        for i in range(numCourses):
            if not dfs(i):
                return []
        return res

        