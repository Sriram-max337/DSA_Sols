class Solution:
    def firstBadVersion(self, n: int) -> int:
        l,r = 1,n
        HM = {}
            
        while l < r:
            mid = (l + r)//2
            if l not in HM:
                HM[l] = isBadVersion(l)

            if r not in HM:
                HM[r] = isBadVersion(r)

            if mid not in HM:
                HM[mid] = isBadVersion(mid)

            lv, midv, rv = HM[l], HM[mid], HM[r]

            if lv and midv and rv:
                return l

            if not lv and not midv and not isBadVersion(r-1) and rv:
                return r

            if midv and not isBadVersion(mid-1):
                return mid

            if not lv and midv and rv:
                l,r = l,mid

            if not lv and not midv and rv:
                l,r = mid, r

        return l