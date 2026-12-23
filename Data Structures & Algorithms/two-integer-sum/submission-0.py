class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans = []
        index1 = 0
        index2 = 1
        for val1 in nums:
            index2 = index1 +1 
            for val2 in nums[index2:]:
                if (val1+val2) == target:
                    ans.append(index1)
                    ans.append(index2)
                    return ans
                index2 += 1
            index1 += 1

