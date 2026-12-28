# Minimum Difficulty of a Job Schedule
# https://leetcode.com/problems/minimum-difficulty-of-a-job-schedule/

class Solution:
    def minDifficulty(self, jobDifficulty: list[int], d: int) -> int:
        dp = {}
        dp[len(jobDifficulty), 0] = 0
        for i in range(1, d+1):
            dp[len(jobDifficulty), i] = 10000000
        for j in range(1, len(jobDifficulty)):
            dp[j, 0] =  10000000
        for i in range(len(jobDifficulty)-1, -1, -1):
            for k in range(1, d+1):
                max1 = 0
                list1= []
                for j in range(i, len(jobDifficulty)):
                    if jobDifficulty[j] > max1:
                        max1 = jobDifficulty[j]
                    list1.append(max1+dp[j+1, k-1])
                dp[i, k] = min(list1)
        if dp[0, d] >=  10000000:
            return -1
        return(dp[0, d])
