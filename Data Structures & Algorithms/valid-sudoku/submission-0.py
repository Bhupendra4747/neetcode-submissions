class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        rows = [set() for _ in range(9)]
        colms = [set() for _ in range(9)]
        grids = [set() for _ in range(9)]

        # check for rows
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                c = (i//3)*3 + (j//3) 
                if board[i][j] in rows[i] or board[i][j] in colms[j] or board[i][j] in grids[c]:
                    return False
                else:
                    rows[i].add(board[i][j])
                    colms[j].add(board[i][j])
                    grids[c].add(board[i][j])
                
        return True
        