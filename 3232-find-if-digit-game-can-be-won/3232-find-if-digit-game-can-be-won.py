class Solution:
    def canAliceWin(self, nums: list[int]) -> bool:
        s = d = 0
        for x in nums:
            if x < 10:
                s += x
            else:
                d += x
        return s != d