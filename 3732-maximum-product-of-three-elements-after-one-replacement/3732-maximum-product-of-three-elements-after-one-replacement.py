class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        a = 10 ** 5
        return a * max(
            abs(nums[0] * nums[1]),
            abs(nums[0] * nums[-1]),
            abs(nums[-1] * nums[-2])
        )