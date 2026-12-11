class Solution:
    def _frequency(self, s):
        _result = ""
        _mydictionary = {}
        for x in s:
            _mydictionary[x] = _mydictionary.get(x, 0) + 1

        _sortedChar = sorted(_mydictionary.items(), key = lambda x : x[1], reverse = True)

        for ch, freq in _sortedChar:
            _result = _result + (ch * freq)

        return _result
_answer = Solution()
s = "tree"
print(_answer._frequency(s))


'''
Time  Complexity - O(n) + O(n log n) + O(n) - O(n log n)
Space Complexity - O(52) + O(52) + O(n) - O(n)
'''


