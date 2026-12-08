class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sorted_t = "".join(sorted(t))
        sorted_s = "".join(sorted(s))

        if len(t) <= len(s):
            length = len(t)
        else: 
            length = len(s)

        for i in range (length):
            if sorted_t[i] != sorted_s[i] or len(t) != len(s):
                return False
            else:
                continue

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

"""
Time & Space complexity: 
Time  complexity: O (n log n + m long m)
Space Complexity: O (1) or O (n + m)
"""
