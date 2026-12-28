# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        common = None
        def dfs(node):
            nonlocal common
            if not node:
                return False
            
            if p == node or q == node:
                current = True
            else:
                current = False

            right = dfs(node.right)
            left = dfs(node.left)
        
            if left + right + current >= 2:
                common = node
            return left or right or current
            
            
        dfs(root)
        return common
                
            


        
        