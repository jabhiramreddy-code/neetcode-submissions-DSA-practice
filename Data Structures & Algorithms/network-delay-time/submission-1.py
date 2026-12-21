class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = collections.defaultdict(list)
        for u,v,w in times:
            edges[u].append((v,w))
        minHeap = [(0,k)]
        visited = set()
        t = 0
        while minHeap:
            w,node = heapq.heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)
            t=w

            for n2,w2 in edges[node]:
                if n2 not in visited:
                    heapq.heappush(minHeap,(w2+w,n2))
        return t if len(visited) == n else -1

        