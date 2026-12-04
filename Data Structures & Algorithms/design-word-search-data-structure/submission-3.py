class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if not c in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.isEnd = True
        

    def search(self, word: str) -> bool:
        def dfs(j,root):
            cur = root

            for i in range(j,len(word)):
                c= word[i]
                if c == '.':
                    for cc in cur.children.values():
                        if dfs(i+1,cc):
                            return True
                    return False
                else:
                    if not c in cur.children:
                        return False
                    cur = cur.children[c]
            return cur.isEnd
        return dfs(0,self.root)

        
        
