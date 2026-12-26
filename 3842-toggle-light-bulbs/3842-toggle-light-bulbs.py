class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = [0] * 101
        for b in bulbs:
            res[b] ^= 1
        
        return [b for b,state in enumerate(res) if state == 1]