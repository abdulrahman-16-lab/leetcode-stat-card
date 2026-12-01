from collections import Counter

class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        res = 0
        for k, v in Counter(answers).items():
            g = k + 1
            res += ((v + g - 1) // g) * g
        return res