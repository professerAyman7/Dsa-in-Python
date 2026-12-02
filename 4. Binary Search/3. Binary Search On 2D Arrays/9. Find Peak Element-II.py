# Brute Solution
class Solution:
    def peakElement(self, matrix):
        largetElement = float("-inf")
        row = len(matrix)
        column = len(matrix[0])

        for x in range(row):
            for y in range(column):
                if matrix[x][y] > largetElement:
                    largetElement = matrix[x][y]
                    indexRow = x
                    indexColumn = y
        return [indexRow, indexColumn]


s = Solution()
matrix = [
    [4, 2, 5, 1, 4, 5],
    [2, 9, 3, 2, 3, 2],
    [1, 7, 6, 0, 1, 3],
    [3, 6, 2, 3, 7, 2],
]
print(s.peakElement(matrix))


"""
n - number of rows
m - number of columns
Time  Complexity - O(n * m)
Space Complexity - O(1)
"""


