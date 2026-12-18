class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        pn = [nums[0]] * len(nums)
        pc = [cost[0]] * len(nums)
        for i in range(1, len(nums)):
            pn[i] = pn[i - 1] + nums[i]
            pc[i] = pc[i - 1] + cost[i]

        dp = [inf] * len(nums)
        for i in range(len(nums)):
            for j in range(i + 1):
                left = pc[j - 1] if j - 1 >= 0 else 0
                dp[i] = min(
                    dp[i], 
                    (dp[j - 1] if j - 1 >= 0 else 0) +
                    pn[i] * (pc[i] - left) + k * (pc[len(nums) - 1] - left)
                )
        return dp[-1]