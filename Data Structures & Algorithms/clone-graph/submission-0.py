"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return node

        adj = defaultdict(list)
        
        def dfs(node):
            if not node or node.val in adj:
                return
            
            adj[node.val] = [i.val for i in node.neighbors]
            for i in node.neighbors:
                dfs(i)
        
        dfs(node)
        print(adj)

        head = Node(node.val)
        nodes = defaultdict(Node)
        def create(curr):
            nodes[curr.val] = curr
            for i in adj[curr.val]:
                curr.neighbors.append(nodes.get(i, Node(i)))
                if i not in nodes:
                    create(curr.neighbors[-1])
        
        create(head)
        return head