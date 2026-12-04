class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total & 1:
            return False
        target = total // 2
        dp = 1
        for num in nums:
            dp |= dp << num
        return bool((dp >> target) & 1)