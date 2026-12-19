# Vertical Order Traversal of a Binary Tree
# https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        list2 = []
        stack = []
        stack.append((0, 0, root))
        while stack:
            y = stack.pop()
            
            if y[2] is not None:
                list2.append((y[0], y[1], y[2].val))
                stack.append((y[0]-1, y[1]+1, y[2].left))
                stack.append((y[0]+1, y[1]+1, y[2].right))
        print(list2)
        list3 = sorted(list2)
        print(list3)
        answer = []
        temp = []
        curr = list3[0][0]
        for a, x in enumerate(list3):
            if x[0] == curr:
                temp.append(x[2])
                if a == len(list3)-1:
                    answer.append(temp)
                
            else:
                answer.append(temp)
                temp = [x[2]]
                curr = x[0]
                if a == len(list3)-1:
                    answer.append(temp)
        return answer
