# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.maxd = 0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def maxDepth(root: Optional[TreeNode]):
            if not root:
                return 0
            left = maxDepth(root.left)
            right = maxDepth(root.right)
            self.maxd = max(self.maxd, left + right)
            return 1 + max(left, right)
        
        maxDepth(root)
        return self.maxd
