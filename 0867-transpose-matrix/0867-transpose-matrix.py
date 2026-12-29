class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        row , col = len(matrix) , len(matrix[0])
        res = [[0] * row for _ in range(col)]
        for r in range(row):
            for c in range(col):
                res[c][r] = matrix[r][c]
        return res 