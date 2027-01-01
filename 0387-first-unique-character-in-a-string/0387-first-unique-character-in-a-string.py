class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = [0] * 26
        base = ord("a")

        for ch in s:
            freq[ord(ch) - base] += 1

        for i, ch in enumerate(s):
            if freq[ord(ch) - base] == 1:
                return i

        return -1