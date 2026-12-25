class Solution:
    def nthUglyNumber(self, n: int) -> int:
        dp = [1] * n
        p2 = p3 = p5 = 0

        for i in range(1, n):
            next2 = dp[p2] * 2
            next3 = dp[p3] * 3
            next5 = dp[p5] * 5

            nxt = min(next2, next3, next5)
            dp[i] = nxt

            if nxt == next2:
                p2 += 1
            if nxt == next3:
                p3 += 1
            if nxt == next5:
                p5 += 1

        return dp[-1]