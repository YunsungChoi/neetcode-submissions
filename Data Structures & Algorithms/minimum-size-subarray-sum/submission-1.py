class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        localSum = 0
        l = 0
        res = float("inf")

        for r in range(len(nums)):
            localSum += nums[r]
            while localSum >= target:
                res = min(res, (r - l + 1))
                localSum -= nums[l]
                l += 1
                
        return 0 if res == float("inf") else res


        