# My version
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        chars = {}
        for char in s:
            chars[char] = chars.get(char, 0) + 1
        
        for char in t:
            if char in chars:
                chars[char] = chars.get(char) - 1
                if chars.get(char) == 0:
                    del chars[char]
            else:
                return False
        if len(chars) == 0:
            return True
        else:
            return False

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
            


        

        
        