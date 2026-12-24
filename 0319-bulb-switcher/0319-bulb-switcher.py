class Solution:
    def bulbSwitch(self, n: int) -> int:
        res = 0
        while (res + 1) *  (res + 1) <= n:
            res += 1
        return res
