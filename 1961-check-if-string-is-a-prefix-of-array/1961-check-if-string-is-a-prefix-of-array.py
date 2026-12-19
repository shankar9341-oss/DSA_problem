class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        curr = []
        ans = 0
        for w in words:
            curr += [w]
            ans += len(w)
            if ans == len(s):
                if "".join(curr) == s:
                    return True
        return False