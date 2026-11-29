class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) * len(matrix[0]) - 1

        while left <= right:
            mid = left + (right - left) // 2

            i_1 = mid // len(matrix[0])

            i_2 = mid % len(matrix[0])

            if matrix[i_1][i_2] > target:
                right = mid - 1
            elif matrix[i_1][i_2] < target:
                left = mid + 1
            else:
                return True
        
        return False
