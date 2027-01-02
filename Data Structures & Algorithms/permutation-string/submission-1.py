class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Count = Counter(s1)
        s2Count = Counter(s2[:len(s1)])
        
        l = 0
        for r in range(len(s1), len(s2)):
            if s1Count == s2Count:
                return True
            s2Count[s2[l]] -= 1
            s2Count[s2[r]] += 1
            l += 1

        return s1Count == s2Count
        