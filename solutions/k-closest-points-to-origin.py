# K Closest Points to Origin
# https://leetcode.com/problems/k-closest-points-to-origin/

import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        list = []

        for a, x in enumerate(points):
            list.append((a, math.sqrt(x[0]**2 + x[1]**2)))
        list.sort(key=lambda t: t[1])
        print(list)
        answer = []
        for i in range(k):
            answer.append(points[list[i][0]])
        return answer
