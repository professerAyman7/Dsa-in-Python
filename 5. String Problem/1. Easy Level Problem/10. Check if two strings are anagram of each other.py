# Optimal Solution
class Solution:
    def validAnagram(self, s, t):
        if len(s) != len(t):
            return False
        myDictionary = {}
        for x in s:
            myDictionary[x] = myDictionary.get(x, 0) + 1
        for y in t:
            if y not in myDictionary:
                return False
            else:
                if myDictionary[y] == 0:
                    return False
                else:
                    myDictionary[y] -= 1
        return True

answer = Solution()
s = "anagram"
t = "nagaram"
print(answer.validAnagram(s, t))


'''
Time  Complexity - O(2n) - O(n)
Space Complexity - O(26) - O(1)
'''

