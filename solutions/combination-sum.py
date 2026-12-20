# Combination Sum
# https://leetcode.com/problems/combination-sum/

class Solution:
    def dfs(self, temp, answer, t, i, candidates):
       
        if i == len(candidates):
            return
        y = sum(temp)
        if y > t:
            return
        if y == t:    
            if temp not in answer: 
                answer.append(temp)
        
        self.dfs(temp + [candidates[i]], answer, t, i, candidates)
        self.dfs(temp, answer, t, i+1 , candidates)
        return
        

    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        answer = []
        temp = []
        i = 0
        self.dfs(temp, answer, target, i, candidates)
        return answer
