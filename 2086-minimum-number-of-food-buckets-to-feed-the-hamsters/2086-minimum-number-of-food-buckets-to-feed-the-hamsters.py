class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if not any(c == '.' for c in hamsters): return -1
        if not any(c == 'H' for c in hamsters): return 0
        if hamsters[:2] == 'HH' or hamsters[-2:] == 'HH': return -1
        if 'HHH' in hamsters: return -1

        n = len(hamsters)
        hamsters = list(hamsters)
        res = 0
        for i in range(1, n - 1):
            prev, curr, next = hamsters[i - 1], hamsters[i], hamsters[i + 1]
            if curr == '.'and prev == 'H' and next == 'H':
                res += 1
                hamsters[i - 1] = "."
                hamsters[i + 1] = "."

        for i in range(n):
            if hamsters[i] == 'H': res += 1
        return res