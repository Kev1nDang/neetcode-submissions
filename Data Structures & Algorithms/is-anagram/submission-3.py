class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       hashmap_s = {}
       hashmap_t = {}
       if len(s) != len(t):
        return False
       
       for char in s:
        if char not in hashmap_s:
            hashmap_s[char] = 1

        elif char in hashmap_s:
            hashmap_s[char] += 1 

       for char in t:
        if char not in hashmap_t:
            hashmap_t[char] = 1

        elif char in hashmap_t:
            hashmap_t[char] += 1 


       for key in hashmap_s:
            if hashmap_s.get(key) != hashmap_t.get(key):
                return False
       return True
    
