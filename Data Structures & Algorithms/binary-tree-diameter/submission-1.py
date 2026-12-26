# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        longest = 0
        def dfs(node):
            nonlocal longest
            if not node:
                return 0
            
            right = dfs(node.right)
            left = dfs(node.left)
            longest = max(longest, right + left)

            depth = 1 + max(right, left)
            return depth

        depth = dfs(root)
        return longest