class Solution:

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9): # Go through each Row
            rowset = set()
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in rowset:
                    return False
                rowset.add(board[i][j])
    
        for i in range(9): # Go through each Col
            colset = set()
            for j in range(9):
                if board[j][i] == ".":
                    continue
                if board[j][i] in colset:
                    return False
                colset.add(board[j][i])
        

        for boxrow in range(3): # Go through each Box
            for boxcol in range(3):
                colstart = boxcol * 3
                rowstart = boxrow * 3
                boxset = set()
                for y in range(colstart, colstart + 3):
                    for x in range(rowstart, rowstart + 3):
                        if board[x][y] == ".":
                            continue
                        if board[x][y] in boxset:
                            return False
                        boxset.add(board[x][y])
        
        return True
                



        

