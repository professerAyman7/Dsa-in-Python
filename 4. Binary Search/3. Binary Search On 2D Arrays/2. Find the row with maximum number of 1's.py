# Optimal Solution
class Solution:
    def lowerBound(self, matrix, i):
        n    = len(matrix[i])
        low  = 0
        high = n - 1
        lowerBoundIndex = n
        # Time Complexity - O(log 2 (column))
        while low <= high:
            mid = (low + high) // 2
            if matrix[i][mid] == 1:
                lowerBoundIndex = mid
                high = mid - 1
            else:
                low  = mid + 1
        return lowerBoundIndex
    def maximumOnes(self, matrix):
        rows = len(matrix)
        column = len(matrix[0])
        maxCount = 0
        rowIndex = -1
        # Time Complexity - O(rows * (log 2 (column)))
        for x in range(rows):
            indexStart = self.lowerBound(matrix, x)
            count = column - indexStart
            if maxCount < count:
                maxCount = count
                rowIndex = x
        return rowIndex

s = Solution()
# matrix = [
#     [0, 0, 1, 1, 1],
#     [0, 0, 0, 0, 0],
#     [0, 1, 1, 1, 1],
#     [0, 0, 0, 0, 0],
#     [0, 1, 1, 1, 1],
# ]

matrix = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
]
print(s.maximumOnes(matrix))


'''
Time  Complexity - O(rows * (log 2 (column)))
Space Complexity - O(1)
'''

