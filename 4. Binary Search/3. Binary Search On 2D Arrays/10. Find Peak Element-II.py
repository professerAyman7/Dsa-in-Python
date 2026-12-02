class Solution:
    def peakElement(self, mat):
        rows    = len(mat)
        columns = len(mat[0])
        low  = 0
        high = columns - 1
        while low <= high:
            midColumn = (low + high) // 2
            maxRow    = 0
            for x in range(rows):
                if mat[x][midColumn] > mat[maxRow][midColumn]:
                    maxRow = x
            maxValueMid = mat[maxRow][midColumn]
            if midColumn - 1 >= 0:
                leftValue = mat[maxRow][midColumn - 1]
            else:
                leftValue = -1
            if midColumn + 1 < columns:
                rightValue = mat[maxRow][midColumn + 1]
            else:
                rightValue = -1

            if maxValueMid > leftValue and maxValueMid > rightValue:
                return [maxRow, midColumn]
            elif leftValue > maxValueMid:
                high = midColumn - 1
            else:
                low  = midColumn + 1
s = Solution()
mat = [
    [4, 2, 5, 1, 4, 5],
    [2, 9, 3, 2, 3, 2],
    [1, 7, 6, 0, 1, 3],
    [3, 6, 2, 3, 7, 2],
]

print(s.peakElement(mat))


'''
n - number of rows
m - number of column
Time  Complexity - O(n * log 2 (m))
Space Complexity - O(1)
'''




