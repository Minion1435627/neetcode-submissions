class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        S = {}
        arr = []
        for i in nums:
            S[i] = S.get(i, 0) + 1
        for num, cnt in S.items():
            arr.append([cnt, num])
        arr.sort()

        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
        return res