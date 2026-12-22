class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = {src: [] for src, dst in tickets}
        
        for src, dst in tickets:
            adj[src].append(dst)
        
        # Sort so pop(0) always gets lexicographically smallest
        for src in adj:
            adj[src].sort()
        
        res = []
        
        def dfs(src):
            # Exhaust ALL outgoing edges from src first
            while src in adj and adj[src]:
                dest = adj[src].pop(0)  # Take smallest next hop
                dfs(dest)  # Go there
            # Only add src to result AFTER we've exhausted all its edges
            res.append(src)
        
        dfs("JFK")
        res.reverse()  # Reverse because we appended in reverse order
        
        return res