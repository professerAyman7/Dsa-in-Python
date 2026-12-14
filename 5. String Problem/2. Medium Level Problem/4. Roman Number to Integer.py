class Solution:
    def _romanLetters(self, s):
        _romanLetterDictionary = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }
        result = 0
        for x in range(len(s) - 1):
            if _romanLetterDictionary[s[x]] >= _romanLetterDictionary[s[x + 1]]:
                result += _romanLetterDictionary[s[x]]
            else:
                result -= _romanLetterDictionary[s[x]]
        return result + _romanLetterDictionary[s[-1]]


_answer = Solution()
s = "MCMXCIV"
print(_answer._romanLetters(s))


"""
Time  Complexity - O(n)
Space Complexity - O(7) - O(1)
"""
