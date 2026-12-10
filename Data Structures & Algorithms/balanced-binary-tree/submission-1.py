# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    balanced = True

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.dfs(root)
        return self.balanced
    
    def dfs(self, root: Optional[TreeNode]):
        if not root:
            return 0
        
        left = self.dfs(root.left)
        right = self.dfs(root.right)

        self.balanced = self.balanced and (-1 <= left - right <= 1)

        return 1 + max(left, right)