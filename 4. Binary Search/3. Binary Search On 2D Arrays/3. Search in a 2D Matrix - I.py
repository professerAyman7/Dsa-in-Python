# Brute Solution
class Solution:
    def search(self, matrix, target):
        rows = len(matrix)
        column = len(matrix[0])

        for x in range(rows):
            for y in range(column):
                if matrix[x][y] == target:
                    return True
        return False


s = Solution()
matrix = [[4, 5, 8, 10], [13, 14, 17, 19], [20, 22, 23, 28]]
target = 23
print(s.search(matrix, target))


'''
n - number of rows
m - number of columns
Time  Complexity - O(n * m)
Space Complexity - O(1)
'''