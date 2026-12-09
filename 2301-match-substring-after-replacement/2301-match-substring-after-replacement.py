class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        sett = set()
        for i in range(m - 1, n):
            sett.add(s[i - m + 1:i + 1])
        
        mp = defaultdict(set)

        for odd,new in mappings:
            mp[new].add(odd)

        for u in sett:
            if sub == u:
                return True
            valid = True

            for i in range(m):
                if sub[i] == u[i] or (u[i] in mp and sub[i] in mp[u[i]]):
                    continue
                else:
                    valid = False
                    break 
            if not valid:
                continue
            
            return True
        return False
