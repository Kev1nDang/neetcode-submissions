class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        output = []
        for val in nums:
            if val not in hashmap:
                hashmap[val] = 1
            else:
                hashmap[val] += 1
        
        
        output = sorted(hashmap, key = lambda x: hashmap[x], reverse = True)
        return output[:k]