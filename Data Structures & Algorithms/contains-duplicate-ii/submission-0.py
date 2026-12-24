class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set()
        for ind, num in enumerate(nums):
            if num not in window:
                window.add(num)
                if ind >= k:
                    window.remove(nums[ind-k])
            else:
                return True

        return False
        
        

        
        