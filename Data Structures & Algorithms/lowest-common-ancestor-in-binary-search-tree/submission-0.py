# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        ans = None
        def findpq(root):
            nonlocal ans
            if not root or ans:
                return False, False

            p1, q1 = findpq(root.left)
            p2, q2 = findpq(root.right)
            is_p = root.val == p.val or p1 or p2
            is_q = root.val == q.val or q1 or q2

            print(root.val, is_p, is_q)

            if is_p and is_q and not ans:
                ans = root
            
            return is_p, is_q
        
        findpq(root)
        return ans