class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        coord = {}
        for i in range(9):
            row_freq = defaultdict(int)
            colf = defaultdict(int)
            for j in range(9):
                # print(f"cell({i},{j}): {board[i][j]}")
                if board[i][j] != ".":
                    coord[(i,j)] = board[i][j] 
                    row_freq[board[i][j]] += 1
                if board[j][i] != ".":
                    colf[board[j][i]] += 1
            if (row_freq and max(list(row_freq.values())) > 1) or (colf and (max(list(colf.values())) > 1)):
                print(row_freq)
                print(row_freq)
                return False

        # 3x3 checks
        for i in range(3, 12, 3):
            seen = set()
            for j in range(3, 12, 3):
                print(i,j, i-3, j-3)
                citems = []
                for item in coord:
                    if item[0] >= i-3 and item[0] < i and item[1] >= j-3 and item[1] < j:
                        citems.append(coord[item])
                # print(citems)
                cfreq = Counter(citems)
                print(cfreq)
                if cfreq and max(cfreq.values()) > 1:
                    return False

        return True