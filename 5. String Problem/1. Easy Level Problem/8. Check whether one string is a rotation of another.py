class Solution:
    def rotate(self, s, goal):
        if len(s) != len(goal):
            return False
        # Time Complexity - O(n)
        newString = s + s
        # Time Complexity - O(n)
        if goal in newString:
            return True
        
        return False
answer = Solution()
s = "abcde"
goal = "cdeab"
print(answer.rotate(s, goal))


'''
Time  Complexity - O(2n) - O(n)
Space Complexity - O(2n) - O(n)
'''




