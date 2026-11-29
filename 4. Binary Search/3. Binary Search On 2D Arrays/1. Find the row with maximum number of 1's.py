# Brute Solution
class Solution:
    def maximumOnes(self, matrix):
        rows = len(matrix)
        countOne = 0
        maxcount = 0
        smallestIndex = -1
        for i in range(rows):
            for x in matrix[i]:
                if x == 1:
                    countOne += 1
            if maxcount < countOne:
                maxcount = countOne
                smallestIndex = i
            countOne = 0
        return smallestIndex


s = Solution()
matrix = [
    [0, 0, 1, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1],
]
# matrix = [
#     [0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0],
# ]
print(s.maximumOnes(matrix))


'''
n - number of rows
m - number of columns
Time  Complexity - O(n * m)
Space Complexity - O(1)
'''


