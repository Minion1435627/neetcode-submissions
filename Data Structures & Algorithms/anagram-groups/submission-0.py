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


"""These two solutions (one and two) have the same complexity. 
Any difference you're seeing comes from runtime noise or small constant factors, not from Big-O.

So why might the numbers look different?

1. LeetCode/NeetCode runtimes are noisy.
The "ms" and "beats X%" numbers change every time you submit, even with identical code, depending on server load. Differences of 10–30% mean nothing. Submit the same code twice and you'll see it change.

2. Small constant-factor differences.

Solution 1 does two lookups when a key exists: key in S, then S[key].
Solution 2 does one lookup: S[key], and defaultdict is implemented in C.

So Solution 2 can be slightly faster in practice, but only by a constant factor. Big-O ignores constants, so both stay O(n · k log k).

3. The complexity analyser may be inconsistent.
If you saw different complexities from an automatic tool such as an AI complexity checker, it can label the same algorithm differently. Trust your own analysis: count what happens per item, then multiply by the number of items."""