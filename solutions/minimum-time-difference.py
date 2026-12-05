# Minimum Time Difference
# https://leetcode.com/problems/minimum-time-difference/

class Solution:
    def helper(self, timePoints, pivot):
        larger = []
        smaller = []
        for x in range(1, len(timePoints)):
            if timePoints[x] > pivot:
                larger.append(timePoints[x])
            else:
                smaller.append(timePoints[x])
        return larger, smaller
    def quicksort(self, timePoints):
        if len(timePoints) == 0:
            return []
        if len(timePoints) == 1:
            return [timePoints[0]]
        pivot = timePoints[0]
        larger, smaller = self.helper(timePoints, pivot)
        larger = self.quicksort(larger)
        smaller = self.quicksort(smaller)
        return smaller + [pivot] + larger
    def findMinDifference(self, timePoints: List[str]) -> int:
        list1=[]
        for x in range(0, len(timePoints)):
            
            y = int(timePoints[x][0:2]) * 60 + int(timePoints[x][3:5])
            list1.append(y)
        print(list1)
        list1 = self.quicksort(list1)
       
        print(list1)
        difference = 1000000
        
        for x in range(0, len(list1) -1):
            if list1[x+1] - list1[x] < difference :
                difference = list1[x+1] - list1[x]
        if 1440 - (list1[len(list1)-1] - list1[0]) < difference:
                difference = 1440 - (list1[len(list1)-1] - list1[0])
        return difference
