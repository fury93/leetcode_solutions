class Solution:
    def secondHighest(self, s: str) -> int:
        max_d, second_max_d = -1, -1

        for char in s:
            if char.isdigit():
                char = int(char)
                if char > max_d:
                    second_max_d = max_d
                    max_d = char
                elif max_d > char > second_max_d:
                    second_max_d = char
        
        return second_max_d