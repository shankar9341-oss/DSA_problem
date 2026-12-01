class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a, b)
        ac = math.lcm(a, c)
        bc = math.lcm(b, c)
        period = math.lcm(ab, c) 

        def count_ugly(x: int) -> int:
            return (
                x // a
                + x // b
                + x // c
                - x // ab
                - x // ac
                - x // bc
                + x // period
            )

        ugly_per_period = count_ugly(period)

        full_periods, remainder_rank = divmod(n - 1, ugly_per_period)
        target_in_period = remainder_rank + 1

        left = 1
        right = min(period, 2_000_000_000)

        while left < right:
            mid = (left + right) // 2
            if count_ugly(mid) >= target_in_period:
                right = mid
            else:
                left = mid + 1

        return full_periods * period + left 