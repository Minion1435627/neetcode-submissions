class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        return sorted(s) == sorted(t)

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

"""
Time & Space complexity:
Time  complexity: O (n log n + m log m)
Space Complexity: O (1) or O (n + m)
"""