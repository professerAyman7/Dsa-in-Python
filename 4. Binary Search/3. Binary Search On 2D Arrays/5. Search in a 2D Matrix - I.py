# Optimal Solution
class Solution:
    def search(self, matrix, target):
        rows = len(matrix)
        column = len(matrix[0])

        low = 0
        high = (rows * column) - 1

        while low <= high:
            mid = (low + high) // 2
            if matrix[mid // column][mid % column] == target:
                return True
            elif matrix[mid // column][mid % column] < target:
                low = mid + 1
            else:
                high = mid - 1
        return False


s = Solution()
matrix = [[4, 5, 8, 10], [13, 14, 17, 19], [20, 22, 23, 28]]
target = 23
print(s.search(matrix, target))


'''
n - number of rows
m - number of column
Time  Complexity - O(log 2 (n * m))
Space Complexity - O(1)
'''


