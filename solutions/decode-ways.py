# Decode Ways
# https://leetcode.com/problems/decode-ways/

class Solution:
    def recurse(self, s, map):
            total = 1
            if s in map:
                return map[s]
            if len(s) != 0:
                if s[0] == '0':
                    map[s] = 0
                    return 0
            if len(s) <= 1:
                map[s] = 1
                return 1
            
            if (s[0] == '1' or s[0] == '2') and s[1] != '0' and (s[0] != '2' or int(s[1]) < 7)  and (len(s) < 3 or s[2] != '0'):
                #print(s[1:])
                #print(s[2:])
                y = self.recurse(s[1:], map) + self.recurse(s[2:], map)
                map[s] = y
                return y
            if (s[0] == '1' or s[0] == '2') and s[1] == '0':
                j = self.recurse(s[2:], map)
                map[s] = j
                return j
            else:
                #print("final else:", s[1:])
                n = self.recurse(s[1:], map)
                map[s] = n
                return n
                
    def numDecodings(self, s: str) -> int:
        
        map = {}
        return self.recurse(s, map)
