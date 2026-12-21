from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def parse_lengths(s: str, idx: int):
            lengths = []
            val = 0
            k = idx
            while k < len(s) and s[k].isdigit() and k - idx < 3:
                val = val * 10 + int(s[k])
                k += 1
                lengths.append((val, k))
            return lengths

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # 1. Expand digits in s1
            if i < n1 and s1[i].isdigit():
                for val, next_i in parse_lengths(s1, i):
                    if dp(next_i, j, diff + val):
                        return True
                return False

            # 2. Expand digits in s2
            if j < n2 and s2[j].isdigit():
                for val, next_j in parse_lengths(s2, j):
                    if dp(i, next_j, diff - val):
                        return True
                return False

            # 3. Both are letters (or one side exhausted while the other still has diff)
            if diff > 0:
                # s1 is ahead by `diff`, so s2's letter is absorbed by the wildcard
                return j < n2 and dp(i, j + 1, diff - 1)
            if diff < 0:
                # s2 is ahead by `-diff`, so s1's letter is absorbed by the wildcard
                return i < n1 and dp(i + 1, j, diff + 1)

            # diff == 0: both must have a matching letter at i and j
            if i < n1 and j < n2 and s1[i] == s2[j]:
                return dp(i + 1, j + 1, 0)

            return False

        return dp(0, 0, 0)