# Partition Equal Subset Sum
# https://leetcode.com/problems/partition-equal-subset-sum/

class Solution:
    def backtrack(self, total, i, nums, goal, map):
        if total > goal:
            return None
        if total == goal:
            return total
        if (i, total) in map:
            return map[(i, total)]
        i = i + 1
        if i > len(nums) - 1:
            return None
        map[(i, total)] = self.backtrack(total, i, nums, goal, map)
        y = map[(i, total)] 
        map[(i, total+nums[i])] = self.backtrack(total + nums[i],i, nums, goal, map)
        z = map[(i, total+nums[i])]
        if y is not None:
            return y
        else:
            return z

        
        
    def canPartition(self, nums: list[int]) -> bool:
        total = 0
        for x in nums:
            total += x
        total = total/2
        map = {}
        num = self.backtrack(0, -1, nums, total, map)
        if num == total:
            return True
        return False
