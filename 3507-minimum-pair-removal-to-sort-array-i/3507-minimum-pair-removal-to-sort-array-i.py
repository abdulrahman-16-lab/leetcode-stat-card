class Solution:
    def minimumPairRemoval(self, nums: list[int]) -> int:
        ops = 0
        while any(nums[i] > nums[i + 1] for i in range(len(nums) - 1)):
            idx = min(range(len(nums) - 1), key=lambda i: nums[i] + nums[i + 1])
            nums[idx : idx + 2] = [nums[idx] + nums[idx + 1]]
            ops += 1
        return ops