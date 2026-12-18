# Relook

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])

        def backtrack(row, col, index):
            # Matched every character
            if index == len(word):
                return True

            # Out of bounds or character doesn't match
            if (row < 0 or row >= ROWS or
                col < 0 or col >= COLS or
                board[row][col] != word[index]):
                return False

            # Mark current cell as visited
            char = board[row][col]
            board[row][col] = "#"

            # Explore four directions
            found = (
                backtrack(row + 1, col, index + 1) or
                backtrack(row - 1, col, index + 1) or
                backtrack(row, col + 1, index + 1) or
                backtrack(row, col - 1, index + 1)
            )

            # Undo our choice
            board[row][col] = char

            return found

        # Try every cell as a starting point
        for r in range(ROWS):
            for c in range(COLS):
                if backtrack(r, c, 0):
                    return True

        return False