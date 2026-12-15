class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n = len(land)
        m = len(land[0])

        def bfs(i, j):
            q = deque()
            q.append((i, j))
            land[i][j] = 0
            last = [i, j]

            while q:
                i, j = q.popleft()
                last = [i, j]
                for ni, nj in ((i +1, j), (i - 1, j), (i, j+1), (i, j-1)):
                    if ni < 0 or ni == n or nj < 0 or nj == m or land[ni][nj] == 0: continue
                    land[ni][nj] = 0
                    q.append((ni, nj))

            return last

        res = []
        for i in range(n):
            for j in range(m):
                if land[i][j] == 1:
                    res.append([i,j] + bfs(i,j))
        return res