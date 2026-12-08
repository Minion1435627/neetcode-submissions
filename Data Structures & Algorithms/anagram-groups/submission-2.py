"""
Time & Space Complexity
Time complexity:  O (n * k log k) where n is the length of strs and k is the maximum length of a string in strs.
Space complexity:  O (n * k) where n is the length of strs and k is the maximum length of a string in strs.
"""

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        S = defaultdict(list)
        for item in strs:
            key = ''.join(sorted(item))
            S[key].append(item)

        return list(S.values())


"""
What a set can hold:
The rule: only immutable (hashable) things can go in a set or be a dict key. 
Lists, sets and dicts are mutable, so they can't.

What defaultdict(...) actually controls

The word in the brackets decides only the starting value for a new key. 
It doesn't decide what the keys or the items inside can be
"""