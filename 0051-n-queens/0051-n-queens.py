class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        res: list[list[str]] = []
        board = [["."] * n for _ in range(n)]

        cols: set[int] = set()
        main_diags: set[int] = set()  # r - c
        anti_diags: set[int] = set()  # r + c

        def backtrack(r: int) -> None:
            if r == n:
                res.append(["".join(row) for row in board])
                return

            for c in range(n):
                d1 = r - c
                d2 = r + c
                if c in cols or d1 in main_diags or d2 in anti_diags:
                    continue

                # Place queen
                board[r][c] = "Q"
                cols.add(c)
                main_diags.add(d1)
                anti_diags.add(d2)

                backtrack(r + 1)

                # Undo placement (backtrack)
                board[r][c] = "."
                cols.remove(c)
                main_diags.remove(d1)
                anti_diags.remove(d2)

        backtrack(0)
        return res