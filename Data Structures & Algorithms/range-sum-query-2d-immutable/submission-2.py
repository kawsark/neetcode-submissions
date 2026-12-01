class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self._matrix = matrix
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        i = row1
        res = 0
        while i <= row2:
            j = col1
            rowsum = 0
            while j <= col2:
                rowsum += self._matrix[i][j]
                j += 1
            res += rowsum
            i += 1
    
        return res

        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)