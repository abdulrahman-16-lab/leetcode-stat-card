class Solution:
    def countAndSay(self, n: int) -> str:
        s = "1"
        for _ in range(n - 1):
            out: list[str] = []
            i = 0
            m = len(s)
            while i < m:
                j = i
                while j < m and s[j] == s[i]:
                    j += 1
                out.append(str(j - i))
                out.append(s[i])
                i = j
            s = "".join(out)
        return s