class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        S = defaultdict(list)
        for item in strs:
            key = ''.join(sorted(item))
            S[key].append(item)

        return list(S.values())