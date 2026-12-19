class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        i, L = 0, len(s)
        for w in words:
            j = len(w) + i
            if s[i:j] != w: return False
            i = j
            if i == L: return True
        return False