class Solution:
    def stringReverse(self, string):
        n = len(string)
        string = string[::-1]
        i = 0
        result = []
        while i < n:
            while i < n and string[i] == " ":
                i += 1

            if i >= n:
                break

            j = i
            while j < n and string[j] != " ":
                j += 1

            word = string[i:j][::-1]
            result.append(word)

            i = j
        return " ".join(result)


s = Solution()
string = "*   The sky is blue"
print(s.stringReverse(string))


"""
Time  Complexity - O(3n) - O(n)
Space Complexity - O(n)
"""

