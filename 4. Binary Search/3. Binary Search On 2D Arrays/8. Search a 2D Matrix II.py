# Optimal Solution
class Solution:
    def search(self, matrix, target):
        rows   = len(matrix)
        column = len(matrix[0])

        i, j = 0, column - 1
        while i < rows and j >= 0:
            if matrix[i][j] == target:
                return [i, j]
            elif matrix[i][j] > target:
                j -= 1
            else:
                i += 1
        return [-1, -1]

s = Solution()
matrix = [
    [1, 4, 7, 11, 15],
    [2, 5, 8, 12, 19],
    [3, 6, 9, 16, 22],
    [10, 13, 14, 17, 24],
    [18, 21, 23, 26, 30],
]
target = 16

print(s.search(matrix, target))


'''
n - number of rows
m - number of column
Time  Complextiy - O(n + m)
Space Complexity - O(1)
'''




