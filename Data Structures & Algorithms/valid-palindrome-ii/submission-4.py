class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        def isPalin(l, r, k):
            if k > 1:
                return False
            while l < r:
                if s[l] != s[r]:
                    return isPalin(l + 1, r, k+1) or isPalin(l, r - 1, k + 1)
                l += 1
                r -= 1
            return True

        l, r, k = 0, len(s) -1, 0
        return isPalin(l, r, k)
