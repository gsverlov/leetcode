# Minimum Cost to Cut a Stick
# https://leetcode.com/problems/minimum-cost-to-cut-a-stick/

class Solution:
    def minCost(self, n: int, cuts: list[int]) -> int:
        rdp = {}
        def dfs(l, r):
            if r-l == 1:
                return 0
            if (l, r) in rdp:
                return rdp[(l, r)]
            
            res = 100000000
            for c in cuts:
                if l < c < r:
                    res = min(res, (r-l) + dfs(l, c) + dfs(c, r))
            if res == 100000000: 
                res = 0
            rdp[l, r] = res
            return res
        return dfs(0, n)
