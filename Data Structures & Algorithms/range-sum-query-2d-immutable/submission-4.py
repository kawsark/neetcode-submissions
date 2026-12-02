class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self._matrix = matrix

        self._prefixsum = []
        rowlen = len(matrix[0])
        collen = len(matrix)
        for i in range(len(matrix)+1):
            self._prefixsum.append([0] * (rowlen+1))
        
        i = 1
        while i <= collen:
            j = 1
            while j <= rowlen:
                self._prefixsum[i][j] =  self._prefixsum[i][j-1] + self._prefixsum[i-1][j] + matrix[i-1][j-1] - self._prefixsum[i-1][j-1]

                j += 1
            i += 1   

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        res =  self._prefixsum[row2+1][col2+1] - self._prefixsum[row2+1][col1] - self._prefixsum[row1][col2+1] + self._prefixsum[row1][col1]
    
        return res

        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)