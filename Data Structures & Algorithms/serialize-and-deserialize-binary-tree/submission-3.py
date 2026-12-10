# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        s = ""
        q = deque([root])
        while q:
            curr = q.popleft()
            s += (str(curr.val) if curr else "*") + "," 
            if curr:
                q.append(curr.left)
                q.append(curr.right)
        
        while s and s[-2] == "*":
            s = s[:-2]
        print(s)
        
        return s
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == "":
            return None
        data = data[:-1].split(",")
        root = TreeNode(int(data[0]))
        q = deque([root])
        i = 0
        
        while q and i < len(data):            
            curr = q.popleft()
            i += 1
            if i < len(data) and data[i] != "*":
                curr.left = TreeNode(data[i])
                q.append(curr.left)
            i += 1
            if i < len(data) and data[i] != "*":
                curr.right = TreeNode(data[i])
                q.append(curr.right)

        return root