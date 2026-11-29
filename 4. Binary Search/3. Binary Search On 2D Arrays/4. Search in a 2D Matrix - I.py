# Better Solution
class Solution:
    def binarySearch(self, searchList, target):
        low = 0
        high = len(searchList) - 1
        while low <= high:
            mid = (low + high) // 2
            if searchList[mid] == target:
                return True
            elif searchList[mid] > target:
                high = mid - 1
            else:
                low = mid + 1

    def search(self, matrix, target):
        rows = len(matrix)
        for x in range(rows):
            if matrix[x][0] <= target and matrix[x][-1] >= target:
                if self.binarySearch(matrix[x], target) == True:
                    return True
                else:
                    return False
        return False


s = Solution()
matrix = [[4, 5, 8, 10], [13, 14, 17, 19], [20, 22, 23, 28]]
target = 25
print(s.search(matrix, target))

"""
n - number of rows
m - number of columns
Time  Complexity - O(n + log 2 (m)) - O(n)
Space Complexity - O(1)
"""



