# Implement Trie (Prefix Tree)
# https://leetcode.com/problems/implement-trie-prefix-tree/

class Trie:

    def __init__(self):
        self.map1 = {}
        

    def insert(self, word: str) -> None:
        pref = ""
        for x in range(len(word)-1):
            pref+=word[x]
            self.map1[(pref, 0)] = True
        self.map1[(word, 1)] = True        

    def search(self, word: str) -> bool:
        if (word, 1) in self.map1:
            return True
        return False

    def startsWith(self, prefix: str) -> bool:
        if (prefix, 1) in self.map1 or (prefix, 0) in self.map1:
            return True
        return False
        
# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
