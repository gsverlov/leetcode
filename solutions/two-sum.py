# Two Sum
# https://leetcode.com/problems/two-sum/

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        map = {}
        for x in range(len(nums)):
            if target-nums[x] in map:
                return [map[target-nums[x]], x]
            else:
                map[nums[x]] = x
        return 0
