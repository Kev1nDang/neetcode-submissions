class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_table = {}
        for val in nums:
            if val not in hash_table:
                hash_table[val] = 1;
            else:
                return True
        return False   