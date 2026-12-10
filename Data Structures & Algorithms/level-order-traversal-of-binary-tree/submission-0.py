# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        queue = [root]
        if not root:
            return []

        while queue:
            ans_new = []
            queue_new = []
            for i in queue:
                ans_new.append(i.val)
                if i.left:
                    queue_new.append(i.left)
                if i.right:
                    queue_new.append(i.right)
            
            queue = queue_new
            ans.append(ans_new)
        return ans
        