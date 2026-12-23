class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        r = len(nums)
        nums[:] = nums[-k % len(nums):] + nums[:-k % len(nums)]