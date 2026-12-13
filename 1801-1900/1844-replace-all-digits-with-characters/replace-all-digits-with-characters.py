class Solution:
    def replaceDigits(self, s: str) -> str:
        return ''.join(chr(ord(s[i-1]) + int(s[i])) if i % 2 else s[i] for i in range(len(s)))
        
    def replaceDigits2(self, s: str) -> str:
        res = []
        for i in range(1, len(s), 2):
            print(i)
            c2 = chr(ord(s[i-1]) + int(s[i]))
            res.extend([s[i-1], c2])
        if len(s) % 2:
            res.append(s[-1])

        return ''.join(res)