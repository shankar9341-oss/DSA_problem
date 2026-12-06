class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        ddiff = defaultdict(int)
        for a, b in pairs:
            adj[a].append(b)
            ddiff[a] += 1
            ddiff[b] -= 1

        start = pairs[0][0]
        for k in ddiff:
            if ddiff[k] == 1:
                start = k
                break

        res = []
        def dfs(node):
            while adj[node]:
                nei = adj[node].pop()
                dfs(nei)
                res.append([node, nei])
        dfs(start)
        return res[ ::- 1]