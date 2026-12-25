# Maximum Subarray
# https://leetcode.com/problems/maximum-subarray/

class Solution:
    def subarray(self, nums):
        if len(nums) == 1:
            return nums[0], nums[0], nums[0], nums[0]
        list1 = nums[0:len(nums)//2]
        list2 = nums[len(nums)//2:len(nums)]
        left, pre1, suff1, sum1 = self.subarray(list1)
        right, pre2, suff2, sum2 = self.subarray(list2)
        sumn = sum1 + sum2
        suffix = max(suff2, (sum2+suff1))
        prefix = max(pre1, (sum1+pre2))
        maxn = max(left, right, suff1+pre2)
        print(maxn, prefix, suffix)
        return maxn, prefix, suffix, sumn

    def maxSubArray(self, nums: list[int]) -> int:
        answer = self.subarray(nums)
        return answer[0]
