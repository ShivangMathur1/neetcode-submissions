class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m, n = len(matrix), len(matrix[0])
        left, right, top, bottom = 0, n, 0, m
        ans = []

        while top < bottom and right > left:
            for j in range(left, right):
                ans.append(matrix[top][j])
            top += 1
            
            for i in range(top, bottom):
                print(i, right - 1)
                ans.append(matrix[i][right - 1])
            right -= 1

            if not (left < right and top < bottom):
                break

            for j in range(right - 1, left - 1, -1):
                ans.append(matrix[bottom - 1][j])
            bottom -= 1

            for i in range(bottom - 1, top - 1, -1):
                ans.append(matrix[i][left])
            left += 1

        return ans