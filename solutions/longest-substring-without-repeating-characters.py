# Longest Substring Without Repeating Characters
# https://leetcode.com/problems/longest-substring-without-repeating-characters/

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        map = {}
        longest = 0
        for i in range(len(s)):
            if s[i] not in map:
                right += 1
                map[s[i]] = i
            else:
                right+=1
                if map[s[i]] + 1 > left: 
                    left = map[s[i]] +1
                map[s[i]] = i
            print(left)
            #print(right)
            if right-left > longest:
                
                longest = right-left
        return longest
