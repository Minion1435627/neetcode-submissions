class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        S = {}
        keys = []
        for i in nums:
            S[i] = S.get(i, 0) + 1
        sorted_list = sorted(list(S.values()), reverse = True) [:k]
        for key, value in S.items():
            if value in sorted_list:
                keys.append(key)
                sorted_list.remove(value)
        return keys