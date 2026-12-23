class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            x = nums[i]
            difference = target - x

            if difference in seen:
                return [seen[difference], i]

            if x not in seen:
                seen[x] = i
            
