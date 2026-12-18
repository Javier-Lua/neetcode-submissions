class Solution:
    # Did myself, apart from looking up checking positive and negative diagonals
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        def backtrack(state, row, cols_taken, pos_diag_taken, neg_diag_taken):
            if row > n - 1:
                res.append(state)
            else:
                first = []
                for _ in range(n):
                    first.append(".")
                first = "".join(first)
                for i in range(n):
                    if can_place((row, i), cols_taken, pos_diag_taken, neg_diag_taken):
                        first = first[:i] + "Q" + first[i + 1:]
                        cols_taken.add(i)
                        pos_diag_taken.add(row + i)
                        neg_diag_taken.add(row - i)
                        state.append(first)
                        backtrack(state.copy(), row + 1, cols_taken, pos_diag_taken, neg_diag_taken)
                        state.pop()
                        first = first[:i] + "." + first[i + 1:]
                        cols_taken.remove(i)
                        pos_diag_taken.remove(row + i)
                        neg_diag_taken.remove(row - i)
        
        def can_place(pos, cols_taken, pos_diag_taken, neg_diag_taken):
            if pos[1] in cols_taken or pos[0] + pos[1] in pos_diag_taken or pos[0] - pos[1] in neg_diag_taken:
                return False
            else:
                return True

        backtrack([], 0, set(), set(), set())
        return res