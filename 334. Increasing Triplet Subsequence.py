class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        num1, num2, num3 = nums[0], None, None

        for num in nums:
            if num < num1:
                num1 = num

            if num > num1 and (num2 is None or num < num2):
                num2 = num

            if num3 is None and num2 is not None and num > num2:
                num3 = num

        if num3 is not None and num2 is not None:
            return num1 < num2 < num3

        return False