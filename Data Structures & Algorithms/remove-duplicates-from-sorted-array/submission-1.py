class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        counter = Counter(nums)
        count = 0
        l = 0
        for key in counter.keys():
            nums[l] = key
            count += 1
            l += 1

        return count
        