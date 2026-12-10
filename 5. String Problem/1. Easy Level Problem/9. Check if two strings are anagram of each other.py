# Brute Solution
class Solution:
    def validAnagram(self, s, t):
        if len(s) != len(t):
            return False
        sortS = sorted(s)
        sortT = sorted(t)
        if sortS == sortT:
            return True
        return False
answer = Solution()
s = "anagram"
t = "nagaram"
print(answer.validAnagram(s, t))


'''
n - length of the string
Time  Complexity - O(2(n log n)) - O(n log n)
Space Complexity - O(2n) - O(n)
'''



