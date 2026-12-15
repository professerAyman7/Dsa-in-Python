class Solution:
    def _implementATOI(self, s):
        _lengthS =  len(s)
        _intMax  =  (2**31) - 1
        _intMin  = -(2**31)
        _sign    = 1
        _index   = 0
        _result  = 0
        while _index < _lengthS and s[_index] == " ":
            _index += 1
        if _index < _lengthS:
            if s[_index] == "+":
                _sign   = 1
                _index += 1
            elif s[_index] == "-":
                _sign   = -1
                _index +=  1
        while _index < _lengthS and s[_index].isdigit():
            _digit  = int(s[_index])
            _result = (_result * 10) + _digit 
            _index += 1
            if _result > _intMax:
                if _sign == 1:
                    return _intMax
                else:
                    return _intMin
        return _result * _sign

_answer = Solution()
s       = "  543"
print(_answer._implementATOI(s))


'''
Time  Complexity - O(n)
Space Complexity - O(1)
'''


