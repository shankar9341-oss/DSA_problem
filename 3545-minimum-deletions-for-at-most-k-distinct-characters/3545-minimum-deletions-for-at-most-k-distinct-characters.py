class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = defaultdict(int)
        for char in s:
            d[char] += 1    
        arr = list(d.values())
        arr.sort(reverse = True)
        res = 0
        while len(arr) > k:
            res += arr.pop()
        return res