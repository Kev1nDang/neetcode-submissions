class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in range(9):
            row_set = set()
            for i in range(9):
                if board[r][i] == ".":
                    continue
                elif board[r][i] not in row_set:
                    row_set.add(board[r][i])
                else:
                    return False
        
        for c in range(9):
            col_set = set()
            for i in range(9):
                if board[i][c] == ".":
                    continue
                elif board[i][c] not in col_set:
                    col_set.add(board[i][c])
                else:
                    return False

        for num_square in range(9):
            square_set = set()
            for r in range(3):
                for c in range(3):
                    row = (num_square//3) * 3 + r
                    col = (num_square % 3) * 3 + c
                    if board[row][col] == ".":
                        continue
                    elif board[row][col] not in square_set:
                        square_set.add(board[row][col])
                    else:
                        return False
        return True
