class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        idx = {}
        for i,val in enumerate(nums):
            idx[val] = i

        for prev,next in operations:
            i = idx[prev]
            nums[i] = next
            del idx[prev]
            idx[next] = i

        return nums