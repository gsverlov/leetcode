# Binary Tree Postorder Traversal
# https://leetcode.com/problems/binary-tree-postorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        list = []
        def dfs(node):
            if node == None:
                return
            dfs(node.left)
            dfs(node.right)
            list.append(node.val)
        dfs(root)
        
        return list
