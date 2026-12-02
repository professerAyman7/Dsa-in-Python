# Brute Solution
class Solution:
    def solve(self, matrix, target):
        rows = len(matrix)
        column = len(matrix[0])

        for x in range(rows):
            for y in range(column):
                if matrix[x][y] == target:
                    return [x, y]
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

print(s.solve(matrix, target))


'''
n - number of rows
m - number of columns
Time  Complexity - O(n * m)
Space Complexity - O(1)
'''


