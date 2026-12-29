class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        dup = set()
        for n in nums:
            if n not in dup:
                dup.add(n)
            else:
                dup.remove(n)
        return list(dup)[0]