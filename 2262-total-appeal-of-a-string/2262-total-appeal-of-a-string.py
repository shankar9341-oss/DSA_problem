class Solution:
    def appealSum(self, s: str) -> int:
        l = [-1] * 26
        res = 0
        for i in range(len(s)):
            c = ord(s[i]) - ord("a")
            res += (i - l[c]) * (len(s) - i)
            l[c] = i

        return res