# class Solution:
#     def rotateString(self, s, goal):
#         if len(s) != len(goal):
#             return False
#         checkString = s
#         for x in range(len(checkString)):
#             if checkString == goal:
#                 return True
#             checkString = checkString[-1] + checkString[ : -1]
#         return False
# answer = Solution()
# s = "abcde"
# goal = "cdeab"
# print(answer.rotateString(s, goal))


# '''
# Time  Complexity - O(n ^ 2)
# Space Complexity - O(n)
# '''