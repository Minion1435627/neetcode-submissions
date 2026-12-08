"""
Time & Space complexity: 
Time  complexity: O (n + m)
Space Complexity: O (1)
"""
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1

        for val in count:
            if val != 0:
                return False
        return True       

s = "racecar"
t = "carrace"
is_anagram = Solution().isAnagram(s, t)
print(is_anagram)  # Output: True
s = "jar"
t = "jam"
is_anagram = Solution().isAnagram(s, t)
print(is_anagram)  # Output: False
s = "x"
t = "x"
is_anagram = Solution().isAnagram(s, t)
print(is_anagram)  # Output: True