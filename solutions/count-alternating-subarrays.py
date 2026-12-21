# Count Alternating Subarrays
# https://leetcode.com/problems/count-alternating-subarrays/

class Solution:
    def countAlternatingSubarrays(self, nums: List[int]) -> int:
        count = 1
        map = {}
        map[0] = 1
    
        for i in range(1, len(nums)):
            if nums[i-1] != nums[i]:
                temp = 0
                temp += 1
                temp += map[i-1]
                map[i] = temp
                count+=temp
                temp = 0
            else:
                count += 1
                map[i] = 1
        return count
