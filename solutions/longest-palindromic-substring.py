# Longest Palindromic Substring
# https://leetcode.com/problems/longest-palindromic-substring/

class Solution:
    def longestPalindrome(self, s: str) -> str:
        palindromes = []
        str = s
        for i in range(len(str)):
            curr = 1
            currstr = str[i]
            while i+curr < len(str) and i-curr>=0 and str[i+curr] == str[i-curr]:
                currstr = str[i-curr:i+1+curr]
                curr += 1
            palindromes.append(currstr)
           
            left= 0
            right = 1
            currstr = str[i]
            while i + right <len(str) and i-left >=0 and str[i+right] == str[i-left]:
                currstr = str[i-left:i+right+1]
                right+=1
                left+=1
            palindromes.append(currstr) 
        answer = ""
        maxl = 0
        for x in palindromes:
            if len(x) > maxl:
                answer = x
                maxl = len(x)
        return answer
