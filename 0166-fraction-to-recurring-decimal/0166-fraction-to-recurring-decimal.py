class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"

        res: list[str] = []
        if (numerator < 0) ^ (denominator < 0):
            res.append("-")

        num, den = abs(numerator), abs(denominator)
        res.append(str(num // den))
        rem = num % den
        if rem == 0:
            return "".join(res)

        res.append(".")
        seen_remainders: dict[int, int] = {}

        while rem != 0:
            if rem in seen_remainders:
                idx = seen_remainders[rem]
                res.insert(idx, "(")
                res.append(")")
                break

            seen_remainders[rem] = len(res)
            rem *= 10
            res.append(str(rem // den))
            rem %= den

        return "".join(res)