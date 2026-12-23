class Solution:
    def maxSubArray(self, nums: List[int]) -> int:  
        total = 0
        best = nums[0]
        for val in nums:
            total += val
            if total > best:
                best = total
            if total < 0:
                total = 0
            
        return best
        
            