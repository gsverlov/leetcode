# Remove Duplicate Letters
# https://leetcode.com/problems/remove-duplicate-letters/

class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        stack = []
        map = {}

        for i in range(len(s)):
            if s[i] not in map:
                map[s[i]] = 1
            else:
                map[s[i]]+=1
        print(map)
        set1 = set()

        for i in range(len(s)):
            
            while stack and stack[-1] > s[i] and s[i] not in set1:
                if map[stack[-1]] > 1:
                    map[stack[-1]] -= 1
                    set1.remove(stack[-1]) 
                    stack.pop()
                     
                else:
                    break
            
            if s[i] not in set1:
                stack.append(s[i])
                set1.add(s[i])
            else:
                map[s[i]] -= 1
        print(stack)
        str = ""
        for i in range(len(stack)):
            str += stack[i]
        return str
