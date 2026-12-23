class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_vol = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            length = r - l
            if heights[l] >= heights[r]:
                vol = heights[r] * length
                r -= 1
            else:
                vol = heights[l] * length
                l += 1
            if vol > max_vol:
                max_vol = vol
        return max_vol
        