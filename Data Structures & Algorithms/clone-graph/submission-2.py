"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None
        mapValue = {}
        newNode = Node(node.val);
        mapValue[node.val] = newNode
        q = deque([node])
        visited = set()
        visited.add(node.val)
        while q:
            l = len(q)
            for i in range(l):
                temp = q.popleft()
                visited.add(temp.val)
                newNodeTemp = mapValue[temp.val]
                for j in temp.neighbors:
                    if j.val not in mapValue:
                        tempNode = Node(j.val)
                        mapValue[tempNode.val] = tempNode
                        q.append(j)
                    newNodeTemp.neighbors.append(mapValue[j.val])
                    
                
        return newNode




        