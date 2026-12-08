class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        pr = [nums [0]] * n
        su = [nums[-1]] * n

        for i in range(1, n): 
            pr[i] = pr[i -1] +nums[i]
        for i in range(n - 2, -1, -1): 
            su[i] = su[i + 1] + nums[i]

        res = 0
        mn = inf
        for i in range(n):
            left = pr[i] // (i + 1)
            right = su[i +1] // (n -1- i) if i+1 < n else 0
            curr = abs(left - right)
            if curr < mn:
                mn = curr
                res = i
        return res