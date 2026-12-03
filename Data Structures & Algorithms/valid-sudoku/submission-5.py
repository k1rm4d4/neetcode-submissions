class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def valid_line(start, end, row):
            digits = set()
            for idx in range(start, end):
                if row[idx] != "." and row[idx] in digits:
                    return False
                elif row[idx] != ".":
                    digits.add(row[idx])
            return True

        def build_subbox(startr, startc, board):
            subbox = []
            for irow in range(startr, startr + 3):
                row = []
                for icol in range(startc, startc + 3):
                    # print(f"({startr}, {startc})", board[irow][icol])
                    row.append(board[irow][icol])
                subbox.append(row)
            return subbox


        def valid_subbox(subbox):
            digits = set()
            for irow in range(len(subbox)):
                for icol in range(len(subbox[irow])):
                    if subbox[irow][icol] != "." and subbox[irow][icol] in digits:
                        return False
                    elif subbox[irow][icol] != ".":
                        digits.add(subbox[irow][icol])
            return True


        # check each row
        for row in board:
            # print(valid_line(0, len(row), row))
            if not valid_line(0, len(row), row):
                return False

        # check each column
        for col_idx in range(len(board)):
            # try to avoid append
            col = ["."]*9
            for row_idx in range(len(board)):
                # print(board[row_idx][col_idx], end=" ")
                col[row_idx] = board[row_idx][col_idx]
            if not valid_line(0, len(col), col):
                return False
            # print(col)
            # print("\n")

        # check each subbox
        for irow in range(0, len(board), 3):
            for icol in range(0, len(board), 3):
                # print(f"({irow},{icol})")
                # print(build_subbox(0, 3, board))
                if not valid_subbox(build_subbox(irow, icol, board)):
                    return False

        # final true
        return True

