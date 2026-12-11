class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref[i]: earliest index in t where s[0..i-1] finishes matching (or m if impossible)
        pref = [m] * (n + 1)
        pref[0] = -1
        ti = 0
        for i in range(n):
            while ti < m and t[ti] != s[i]:
                ti += 1
            if ti < m:
                pref[i + 1] = ti
                ti += 1
            else:
                break

        # Already a subsequence without any replacement
        if pref[n] < m:
            return True

        # suff[i]: latest index in t where s[i..n-1] starts matching (or -1 if impossible)
        suff = [-1] * (n + 1)
        suff[n] = m
        ti = m - 1
        for i in range(n - 1, -1, -1):
            while ti >= 0 and t[ti] != s[i]:
                ti -= 1
            if ti >= 0:
                suff[i] = ti
                ti -= 1
            else:
                break

        # Check if replacing s[i] leaves at least one index in t strictly between left and right
        for i in range(n):
            left = pref[i]
            right = suff[i + 1]
            if left != m and right != -1 and right - left >= 2:
                return True

        return False