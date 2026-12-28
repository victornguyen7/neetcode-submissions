class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            row_seen = set()
            for j in range(len(board[i])):
                if board[i][j] == ".":
                    continue
                if board[i][j] in row_seen:
                    return False
                row_seen.add(board[i][j])
        
        for i in range(len(board)):
            col_seen = set()
            for j in range(len(board[i])):
                if board[j][i] == ".":
                    continue
                if board[j][i] in col_seen:
                    return False
                col_seen.add(board[j][i])
        
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                square_seen = set()
                for row in range(i, i + 3):
                    for col in range(j, j + 3):
                        if board[row][col] == ".":
                            continue
                        if board[row][col] in square_seen:
                            return False
                        square_seen.add(board[row][col])

        return True
                