# Allocate Mailboxes
# https://leetcode.com/problems/allocate-mailboxes/

class Solution:
    def minDistance(self, houses: list[int], k: int) -> int:
        houses.sort()  # 1
        def compute_M(x):
            n = len(x)
            M = {}
            for m in range(n):
                i, j, cost = m, m, 0
                M[(i, j)] = 0
                while i - 1 >= 0 and j + 1 < n:
                    i, j = i - 1, j + 1
                    cost += x[j] - x[i]
                    M[(i, j)] = cost
                if m - 1 >= 0:  # 2
                    i, j, cost = m - 1, m, x[m] - x[m - 1]
                    M[(i, j)] = cost
                    while i - 1 >= 0 and j + 1 < n:
                        i, j = i - 1, j + 1
                        cost += x[j] - x[i]
                        M[(i, j)] = cost
            return M
        M = compute_M(houses)
        map = {}
        def dp(i, k):
            if k == 1:
                return [M[(i, len(houses) - 1)]]  # 3
            results = []
            for j in range(i + 1, len(houses)-k+2):
                if (j, k-1) in map:
                    print("hi")
                else:
                    temp = []
                    for p in dp(j, k - 1):
                        temp.append(p)
                    map[(j, k-1)] = min(temp)
                results.append(M[(i, j - 1)] + map[(j, k-1)])
            return results
        return min(dp(0, k))  # 5
