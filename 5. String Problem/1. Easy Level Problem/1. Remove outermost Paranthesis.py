class Solution:
    def removeParanthesis(self, string):
        result = []
        count = 0
        for x in string:
            if x == "(":
                count += 1
                if count > 1:
                    result.append(x)
            else:
                count -= 1
                if count > 0:
                    result.append(x)
        return "".join(result)


s = Solution()
string = "(()())(())"
print(s.removeParanthesis(string))


"""
Python strings are immutable. Every "concatenation"  creates a new string, which takes O(k) time, where k is the current length of result.

In the worst case, this can take O(n²) time.

This Method:
Time  Complexity - O(n)
Space Complexity - O(n)

If we exclude the returned output from auxiliary space, the extra working space is O(1) apart from the result list. But the result list itself requires O(n).
"""


