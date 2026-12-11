class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        suf = [-1] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, 0, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1

        pre = -1
        for i in range(n):
            if suf[i + 1] - pre >= 2:
                return True
            pre += 1
            while pre < m and t[pre] != s[i]:
                pre += 1
            if pre >= m:
                break

        return False