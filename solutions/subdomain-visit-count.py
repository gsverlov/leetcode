# Subdomain Visit Count
# https://leetcode.com/problems/subdomain-visit-count/

class Solution:
    def subdomainVisits(self, cpdomains: List[str]) -> List[str]:
        hash_map = {}
        
        for x in range(0, len(cpdomains)):
            space = 0
            z = 0
            secondcomma = 0
            for y in range(0, len(cpdomains[x])):
                space +=1
                if cpdomains[x][y] == " ":
                    actualspace = space
                if cpdomains[x][y] == "." and z==1:
                    secondcomma = y + 1
                    break
                if cpdomains[x][y] == "." and z == 0:
                    firstcomma = y + 1
                    z=1
                
                
            val = int(cpdomains[x][0:actualspace])
            print(val)
            print(firstcomma)
            print(secondcomma)
            first = cpdomains[x][actualspace:len(cpdomains[x])]
            if secondcomma != 0:
                second = cpdomains[x][firstcomma:len(cpdomains[x])]
                third = cpdomains[x][secondcomma:len(cpdomains[x])]
            else:
                third = cpdomains[x][firstcomma:len(cpdomains[x])]
            
            print(first)
            
            print(third)
            if first in hash_map:
                hash_map[first] += val
            else:
                hash_map[first] = val
            if secondcomma != 0:
                if second in hash_map:
                    hash_map[second] += val
                else:
                    hash_map[second] = val
            if third in hash_map:
                hash_map[third] += val
            else:
                hash_map[third] = val
        answer = []

        for val in hash_map:
            temp = str(hash_map[val]) + " " + val
            answer.append(temp)
        return answer
