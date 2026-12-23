class Solution:
    def firstUniqChar(self, s: str) -> int:

        hash_table = {}
        hash_index = {}
        
        for i in range(len(s)):
            char = s[i]
            if char not in hash_table:
                hash_table[char] = 1
                hash_index[char] = i
            else:
                hash_table[char] += 1
        
        for key in hash_table:
            if hash_table[key] == 1:
                return hash_index[key]
        return -1
        