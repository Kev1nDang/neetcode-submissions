class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        column = len(matrix[0])

        l = 0
        r = row*column - 1

        while l <= r:
            mid = l + (r - l)//2

            row = mid // column
            col = mid % column

            if target == matrix[row][col]:
                return True
            elif target > matrix[row][col]:
                l = mid + 1
            elif target < matrix[row][col]:
                r = mid - 1
        
        return False

        