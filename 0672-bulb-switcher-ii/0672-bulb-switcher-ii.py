class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        res = set()
        n = min(n, 3)

        for mask in range(2 ** 4):
            using = mask.bit_count()
            if using > presses or (presses - using) % 2 != 0: 
                continue

            lights = []
            for i in range(1, n + 1):
                light = 1
                if mask & 1: light ^= 1
                if mask & 2 and i % 2 == 0: light ^= 1
                if mask & 4 and i % 2 == 1: light ^= 1
                if mask & 8 and i % 3 == 1: light ^= 1
                lights.append(light)
            res.add(tuple(lights))

        return len(res)