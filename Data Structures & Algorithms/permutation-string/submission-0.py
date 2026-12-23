class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        #keep track of s1 char, and counto of each one
        s1_hash = {}
        for c in s1:
            if c not in s1_hash:
                s1_hash[c] = 1
            else:
                s1_hash[c] += 1

        s2_window_hash = {}

        #let k be the length of s1 (window size)
        k = len(s1)
        #let n be the length of s2 (entire window)
        n = len(s2) 

        #first case
        for i in range(k):
            if s2[i] not in s2_window_hash:
                s2_window_hash[s2[i]] = 1
            else:
                s2_window_hash[s2[i]] += 1

        #check the two hash for strcutural equality
        if s2_window_hash == s1_hash:
            return True
        
        for i in range (n-k):
            s2_window_hash[s2[i]] -= 1
            if s2_window_hash[s2[i]] == 0:
                del s2_window_hash[s2[i]]
            
            if s2[i+k] not in s2_window_hash:
                s2_window_hash[s2[i+k]] = 1
            else:
                s2_window_hash[s2[i+k]] += 1

            if s2_window_hash == s1_hash:
                return True
        return False

                

