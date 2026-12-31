class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False

        freq = [0] * 26
        base = ord("a")
        for ch in magazine:
            freq[ord(ch) - base] += 1

        for ch in ransomNote:
            idx = ord(ch) - base
            if freq[idx] == 0:
                return False
            freq[idx] -= 1

        return True