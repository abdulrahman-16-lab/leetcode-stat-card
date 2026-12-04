class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        missing = (not has_lower) + (not has_upper) + (not has_digit)

        repeats = []
        i = 0
        while i < n:
            j = i
            while j < n and password[j] == password[i]:
                j += 1
            if j - i >= 3:
                repeats.append(j - i)
            i = j

        if n < 6:
            return max(6 - n, missing)

        replace = sum(x // 3 for x in repeats)
        if n <= 20:
            return max(replace, missing)

        delete = n - 20
        rem_del = delete

        for mod in (0, 1, 2):
            for idx in range(len(repeats)):
                if repeats[idx] < 3 or rem_del <= 0:
                    continue
                if repeats[idx] % 3 == mod:
                    need = min(rem_del, mod + 1)
                    repeats[idx] -= need
                    rem_del -= need

        while rem_del > 0:
            best_idx = -1
            for idx in range(len(repeats)):
                if repeats[idx] >= 3:
                    best_idx = idx
                    break
            if best_idx == -1:
                break
            step = min(rem_del, repeats[best_idx] - 2)
            repeats[best_idx] -= step
            rem_del -= step

        replace = sum(x // 3 for x in repeats if x >= 3)
        return delete + max(replace, missing)