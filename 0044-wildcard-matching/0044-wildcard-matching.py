class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        i = j = 0
        star_idx = -1
        match_idx = 0

        while i < m:
            if j < n and (p[j] == "?" or p[j] == s[i]):
                i += 1
                j += 1
            elif j < n and p[j] == "*":
                star_idx = j
                match_idx = i
                j += 1
            elif star_idx != -1:
                j = star_idx + 1
                match_idx += 1
                i = match_idx
            else:
                return False

        while j < n and p[j] == "*":
            j += 1

        return j == n