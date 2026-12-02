# Better Solution
class Solution:
    def binarySearch(self, searchList, target):
        low = 0
        high = len(searchList) - 1
        while low <= high:
            mid = (low + high) // 2
            if searchList[mid] == target:
                return mid
            elif searchList[mid] > target:
                high = mid - 1
            else:
                low = mid + 1

    def search(self, matrix, target):
        rows = len(matrix)
        for x in range(rows):
            if matrix[x][0] <= target and matrix[x][-1] >= target:
                columnNumber = self.binarySearch(matrix[x], target)
                if columnNumber != None:
                    return [x, columnNumber]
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


"""
n - number of rows
m - number of columns
Time  Complexity - O(n * log 2 (m))
Space Complexity - O(1)
"""

