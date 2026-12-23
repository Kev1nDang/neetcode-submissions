class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            value = nums[i]
            complement = target - value
            if complement in seen:
                return [seen[complement], i]
            seen[value] = i