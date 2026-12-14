# Cheapest Flights Within K Stops
# https://leetcode.com/problems/cheapest-flights-within-k-stops/

from collections import deque
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        list1 = deque()
        map1 = {}

        for i in flights:
            if i[0] in map1:
                 map1[i[0]].append((i[1], i[2]))
            else:
                map1[i[0]] = [(i[1], i[2])]
            if i[1] not in map1:
                map1[i[1]] = []
       
        list2 = []
        list1.append((src, 0, 0))
        depth = 0
        cost = 0
        list3 = []
        map3 = {}
        min = 10000000
        while list1:
            y = list1.popleft()
            
            if y[1] > k+1:
                break
            if y[0] == dst:
                if y[2] < min:
                    min = y[2]
                list3.append(y[2])
            if y[0] in map1:
                item = map1[y[0]]
            
                for x in item:
                    #print(x[1])
                    #print(y[1])
                    if x[0] in map3:
                        if map3[x[0]] > y[2] + x[1]:
                            if min > y[2] + x[1]: 
                                
                                list1.append((x[0], y[1] + 1, y[2] + x[1]))
                    else:
                        if min > y[2] + x[1]: 
                                list1.append((x[0], y[1] + 1, y[2] + x[1]))
                                map3[x[0]] = y[2] + x[1]
        if min == 10000000:
            return -1
        return min
