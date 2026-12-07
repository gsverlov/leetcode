# Sliding Window Maximum
# https://leetcode.com/problems/sliding-window-maximum/

from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()
      
        final = []
        for i in range(0, len(nums)):
            if len(dq) == 0:
                dq.append(i)
            else:
                if nums[dq[-1]] >= nums[i]:
                    dq.append(i)
                else:
                    while len(dq) != 0 and nums[i] > nums[dq[-1]]:
                        dq.pop()
                    dq.append(i)
            if dq[0] < i - k + 1:
                dq.popleft()
            if i>=k-1:
                final.append(nums[dq[0]])
            
        return final
