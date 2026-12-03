# Binary Tree Level Order Traversal
# https://leetcode.com/problems/binary-tree-level-order-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
       answer = []
       num = 1
       que = []
       if root is not None:
        answer.append([root.val])
        que = deque([root])
       else:
        return []

       while que:
        root = que[0]
        if root.left is not None:
            que.append(root.left)
        if root.right is not None:
            que.append(root.right)
        que.popleft()
        num-=1
        if (num == 0):
            children = []
            if len(que) != 0:
                for i in range(len(que)):
                    children.append(que[i].val)
                answer.append(children)
            num = len(que)
       return answer
