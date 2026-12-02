# Path Sum III
# https://leetcode.com/problems/path-sum-iii/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        if root is None:
            return 0
        
        def dfs(root, targetSum, list1):
            answer = 0
            check = 0
            if root is None:
                return 0
            list2 = []
            list2.append(root.val)
            for num in list1:
                list2.append(num + root.val)
            if root.val == targetSum:
                    print("equal")
                    answer +=1
                    check = 1
            for num in list1:
                if root.val + num == targetSum:
                    print("target")
                    answer +=1
                    check = 1
                
            if check == 1:
                print(answer)
                return answer + dfs(root.left, targetSum, list2) + dfs(root.right, targetSum, list2)
            return dfs(root.left, targetSum, list2) + dfs(root.right, targetSum, list2)
        if root.val == targetSum:
            return 1 + dfs(root.left, targetSum, [root.val]) + dfs(root.right, targetSum, [root.val])
        answer = dfs(root.left, targetSum, [root.val]) + dfs(root.right, targetSum, [root.val])
        return answer
