class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        length = len(nums)
        mp = defaultdict(int)
        for num in nums:
            mp[num] += 1

        res = []
        for num, freq in mp.items():
            if freq > length / 3:
                res.append(num)

        return res

        