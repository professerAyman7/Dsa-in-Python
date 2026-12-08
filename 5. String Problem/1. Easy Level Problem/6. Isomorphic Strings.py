class Solution:
    def isomorphicString(self, s, t):
        mappingStoT = {}
        mappingTtoS = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            charS = s[i]
            charT = t[i]
            if charS in mappingStoT:
                if (mappingStoT[charS] != charT):
                    return False
            else:
                mappingStoT[charS] = charT

            if charT in mappingTtoS:
                if (mappingTtoS[charT] != charS):
                    return False
            else:
                mappingTtoS[charT] = charS
        return True
solvedQuestion = Solution()
s = "BADC"
t = "BABA"
print(solvedQuestion.isomorphicString(s, t))


'''
n - length of s or t
Time  Complexity - O(n)
Space Complexity - O(2n) - O(n) 
'''


