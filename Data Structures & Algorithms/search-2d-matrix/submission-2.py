class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix[0])
        low = 0
        high = len(matrix) * len(matrix[0]) - 1
        
        while low <= high:
            mid = int(low + (high - low) / 2)

            if matrix[int(mid / n)][mid % n] < target:
                low = mid + 1
            elif matrix[int(mid / n)][mid % n] > target:
                high = mid - 1
            else:
                return True
        
        return False
