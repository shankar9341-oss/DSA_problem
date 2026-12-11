class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n= len(s)
        m = len(t)
        a = 0
        b = 0
        for char in t:
            if s[b] == char and b < n:
                b += 1
            b = max(b, min(a + 1,n))

            if s[a] == char and a < n:
                a += 1
            if b == n:
                return True
        return False