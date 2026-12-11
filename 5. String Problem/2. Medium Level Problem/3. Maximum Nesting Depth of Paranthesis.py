class Solution:
    def _nestingDepth(self, s):
        _maxDepth     = 0
        _myStack      = []
        _currentDepth = 0
        for x in s:
            if x == "(":
                _currentDepth += 1
                if _currentDepth > _maxDepth:
                    _maxDepth = _currentDepth
                _myStack.append(x)
            # why not else part - why elif part - because it can have other things than brackets
            elif x == ")":
                _currentDepth -= 1
                _myStack.pop()
        return _maxDepth
_answer = Solution()
s = "()(())((()()))"
print(_answer._nestingDepth(s))


'''
Time  Complexity - O(n)
Space Complexity - O(d) - d is the maximum depth
'''