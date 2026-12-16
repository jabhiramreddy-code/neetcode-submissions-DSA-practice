class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        adj = defaultdict(list)

        for i in wordList:
            for j in range(len(i)):
                pattern = i[:j] +"*" +i[j+1:]
                adj[pattern].append(i)
        visited = set([beginWord])
        q = deque([beginWord])
        res = 1
        while q:
            l = len(q)
            for i in range(l):
                temp = q.popleft()
                for j in range(len(temp)):
                    pattern = temp[:j] +"*" +temp[j+1:]
                    for cur in adj[pattern]:
                        if cur in visited:
                            continue
                        if cur == endWord:
                            return res+1
                        q.append(cur)
                        visited.add(cur)
            res+=1
        return 0
        