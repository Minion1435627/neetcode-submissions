class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # sorted_t = "".join(sorted(t))
        # sorted_s = "".join(sorted(s))

        if len(t) != len(s):
            return False

        # for i in range (len(t)):
        #     if sorted_t[i] != sorted_s[i]:
        #         return False
        #     else:
        #         continue

        # return True

        return sorted(t) == sorted(s)


        

        
        