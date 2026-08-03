class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check rows
        for r in range(9):
            unique = set()
            for c in range(9):
                if board[r][c] != ".":
                    if board[r][c] in unique:
                        return False
                    unique.add(board[r][c])

        # check columns
        for c in range(9):
            unique = set()
            for r in range(9):
                if board[r][c] != ".":
                    if board[r][c] in unique:
                        return False
                    unique.add(board[r][c])

        # check squares
        startRs = [0, 0, 0, 3, 3, 3, 6, 6, 6]
        startCs = [0, 3, 6, 0, 3, 6, 0, 3, 6]
        for i in range(9):
            unique = set()
            for r in range(startRs[i], startRs[i] + 3):
                for c in range(startCs[i], startCs[i] + 3):
                    if board[r][c] != ".":
                        if board[r][c] in unique:
                            return False
                        unique.add(board[r][c])
        
        return True

