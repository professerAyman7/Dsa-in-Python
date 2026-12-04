class Solution:
    def remvoeParanthesis(self, s):
        result = ""
        count = 0
        for x in s:
            if x == "(":
                count += 1
                if count > 1:
                    result += x
            else:
                count -= 1
                if count > 0:
                    result += x
        return result


s = Solution()
s = "(()())(())"
print(s.remvoeParanthesis(s))


'''
Time  Complexity - O(n)
Space Complexity - O(1) - ignoring the result otherwise - O(n)
'''




