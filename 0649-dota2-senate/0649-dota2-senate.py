class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)
        radiant = []
        dire = []

        for i, party in enumerate(senate):
            if party == "R":
                radiant.append(i)
            else:
                dire.append(i)

        r_ptr = 0
        d_ptr = 0

        while r_ptr < len(radiant) and d_ptr < len(dire):
            if radiant[r_ptr] < dire[d_ptr]:
                radiant.append(radiant[r_ptr] + n)
            else:
                dire.append(dire[d_ptr] + n)
            r_ptr += 1
            d_ptr += 1

        return "Radiant" if r_ptr < len(radiant) else "Dire"