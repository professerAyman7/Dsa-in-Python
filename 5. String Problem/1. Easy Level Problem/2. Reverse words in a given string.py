class Solution:
    def stringReverse(self, string):
        # Time Complexity - O(n)
        words = string.split()
        # Time Complexity - O(n)
        words.reverse()
        # Time Complexity - O(n)
        return " ".join(words)


s = Solution()
string = "The sky is blue"
print(s.stringReverse(string))


'''
Time  Complexity - O(3n) - O(n)
Space Complexity - O(n)
'''
