class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n - 1):
            for j in range(i + 1, n):
                matrix[i][j] = matrix[j][i] + matrix[i][j]
                matrix[j][i] = matrix[i][j] - matrix[j][i]
                matrix[i][j] = matrix[i][j] - matrix[j][i]

        for i in range(n):
            for j in range(n//2):
                matrix[i][j], matrix[i][n - 1 - j] = matrix[i][n - 1 - j], matrix[i][j]
