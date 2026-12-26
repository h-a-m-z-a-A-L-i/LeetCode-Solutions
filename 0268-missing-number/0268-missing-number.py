class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        xor_sum = len(nums)
        for i, num in enumerate(nums):
            xor_sum ^= i ^ num
        return xor_sum