class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sequence_count = 1
        max_count = 1
        if len(nums) == 0:
            return 0
        nums.sort()

        for i in range(len(nums) - 1):
            if nums[i] + 1 == nums[i+1]:
                sequence_count += 1
                if max_count < sequence_count:
                    max_count = sequence_count
            elif nums[i] == nums[i+1]:
                continue
            else:
                sequence_count = 1
        return max_count
            
        