class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap_s = {}
        hashmap_t = {}
        if len(s) != len(t):
            return False

        for letter in s:
            if letter not in hashmap_s:
                hashmap_s[letter] = 1
            else:
                hashmap_s[letter] += 1
        
        for letter in t:
            if letter not in hashmap_t:
                hashmap_t[letter] = 1
            else:
                hashmap_t[letter] += 1
        
        for key in hashmap_s:
            if hashmap_s.get(key) != hashmap_t.get(key, 0):
                return False
        
        return True