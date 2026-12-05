class Solution:
    def oddNumber(self, num):
        n = len(num)
        for x in range(n - 1, -1, -1):
            if (int(num[x]) % 2)  == 1:
                return num[0 : x + 1]
        return ""
num = "68329668420"
s = Solution()
print(s.oddNumber(num))


'''
Time  Complexity - O(n)
Space Complexity - O(1)
'''



