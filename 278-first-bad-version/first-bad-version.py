class Solution:
    def firstBadVersion(self, n: int) -> int:
        l, r = 1, n
        while l < r:
            m = (l + r) // 2; r = m if isBadVersion(m) else r; l = l if isBadVersion(m) else m + 1
        return l