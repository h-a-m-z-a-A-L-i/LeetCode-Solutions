class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        secret_count = [0] * 10
        guess_count = [0] * 10

        for s_ch, g_ch in zip(secret, guess):
            if s_ch == g_ch:
                bulls += 1
            else:
                secret_count[int(s_ch)] += 1
                guess_count[int(g_ch)] += 1

        cows = sum(min(s, g) for s, g in zip(secret_count, guess_count))
        return f"{bulls}A{cows}B"