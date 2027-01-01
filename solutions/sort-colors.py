# Sort Colors
# https://leetcode.com/problems/sort-colors/

from collections import defaultdict
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        map1 = defaultdict(int)
        map1[0] = 0
        map1[1] = 0
        map1[2] = 0
        for x in nums:
            map1[x] +=1
        left = 0
        right = 0
        for i in range(len(nums)):
            while map1[0] > 0:
                if nums[right] == 0:
                    temp = nums[left]
                    nums[left] = nums[right]
                    nums[right] = temp
                    map1[0] -= 1
                    left+=1
                right += 1
            right = left
            while map1[1] > 0:
                if nums[right] == 1:
                    temp = nums[left]
                    nums[left] = nums[right]
                    nums[right] = temp
                    map1[1] -= 1
                    left+=1
                right +=1
            right = left
        return nums
