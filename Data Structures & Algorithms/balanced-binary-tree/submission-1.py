# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        def height(root):
            m=0
            if root:
                m+=1
                m+=max(height(root.left), height(root.right))
            return m

        height1= height(root.left)
        height2= height(root.right)
        
        if abs(height1-height2)>1:
            return False
        else:
            return self.isBalanced(root.left) and self.isBalanced(root.right)

        
        