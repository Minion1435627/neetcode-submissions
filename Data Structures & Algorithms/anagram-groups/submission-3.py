class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        S = {}
        for item in strs:
            key = ''.join(sorted(item))
            if key in S:
                S[key].append(item)
            else:
                S[key] = [item]

        return list(S.values())