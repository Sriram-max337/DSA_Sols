class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        HM = {}
        n = len(nums)

        def LIS(i):
            if i == 0: 
                return 1

            if i not in HM:
                HM[i] = 1
                for k in range(i-1,-1,-1):
                    if nums[k] < nums[i]:
                        HM[i] = max(HM[i], 1 + LIS(k))

            return HM[i]

        max_len = 0
        for i in range(n):
            max_len = max(max_len, LIS(i))
        return max_len