class Solution:
    def commonPrefix(self, strs):
        if len(strs) == 0:
            return " "
        result = ""
        baseWord = strs[0]
        for x in range(0, len(baseWord)):
            for word in strs[1 : ]:
                if x == len(word) or word[x] != baseWord[x]:
                    return result
            result += baseWord[x]
        return result
        
s = Solution()
strs = [" ", "FLOWER", "FLOWR", "FLIGHT"]
print(s.commonPrefix(strs))


'''
n - length of strs
m - length of longest prefix
Time  Complexity - O(m * n)
Space Complexity - O(1) or O(m)
'''
