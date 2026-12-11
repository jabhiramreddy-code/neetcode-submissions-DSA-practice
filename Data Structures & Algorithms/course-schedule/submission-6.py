class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i:[] for i in range(numCourses)}

        for cr, pre in prerequisites:
            adj[cr].append(pre)

        visited = set()
        def dfs(cr):
            if cr in visited:
                return False
            if adj[cr] == []:
                return True
            
            visited.add(cr)
            for i in adj[cr]:
                if not dfs(i):
                    return False
            visited.remove(cr)
            adj[cr] = []
            return True
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True

        