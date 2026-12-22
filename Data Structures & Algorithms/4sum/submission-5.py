class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        # 3sum + 1 extra for loop. then 4,5,6,7sum requires 4, 5,6, 7 loops?
        # recursion!
        n = len(nums)
        res, quad = [], []
        nums.sort()

        def kSum(k, start, target):
            if k != 2:
                for i in range(start, n - k + 1):
                    if i > start and nums[i] == nums[i-1]: continue
                    else:
                        quad.append(nums[i])
                        kSum(k-1, i +1, target-nums[i])
                        quad.pop()
            else:
                l, r = start, len(nums) - 1
                while l < r:
                    if nums[l] + nums[r] > target:
                        r -= 1
                    elif nums[l] + nums[r] < target:
                        l += 1
                    else:
                        res.append(quad + [nums[l], nums[r]])
                        l += 1
                        r -= 1
                        while l < r and nums[l] == nums[l-1]:
                            l += 1
            
        kSum(4, 0, target)
        return res
                

