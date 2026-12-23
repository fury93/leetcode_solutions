class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = 0
        total = 0
        for i, ch in enumerate(s):
            c = ord(ch) - ord("a")
            total += i - last[c]
            ans += total
            last[c] = i
        return ans