# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:


        def equalNode(p,q):
            if not p and not q:
                return True

            if not p or not q:
                return False   

            if p.val != q.val:
                return False

            left = equalNode(p.left, q.left)
            right = equalNode(p.right, q.right)
            
            return left and right

        return equalNode(p,q)        
                


        