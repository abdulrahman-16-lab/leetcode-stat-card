class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res: list[list[int]] = []
        path: list[int] = []
        n = len(candidates)

        def backtrack(start: int, rem: int) -> None:
            if rem == 0:
                res.append(path.copy())
                return
            for i in range(start, n):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                val = candidates[i]
                if val > rem:
                    break
                path.append(val)
                backtrack(i + 1, rem - val)
                path.pop()

        backtrack(0, target)
        return res