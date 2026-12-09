class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)
        masks = defaultdict(int)
        for i, char in enumerate(sub):
            bit = 1 << i
            masks[char] |= bit
            for replacement in allowed.get(char, ()):
                masks[replacement] |= bit
        state = 0
        complete = 1 << (len(sub) - 1)
        for char in s:
            state = ((state << 1) | 1) & masks.get(char, 0)
            if state & complete:
                return True
        return False

    def matchReplacement2(
        self, s: str, sub: str, mappings: List[List[str]]
    ) -> bool:
        n = len(s)
        m = len(sub)
        mapping = defaultdict(set)
        for p in mappings:
            mapping[p[0]].add(p[1])
        for i in range(n - m + 1):
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mapping[sub[j]]:
                    break
                if j == m - 1:
                    return True
        return False