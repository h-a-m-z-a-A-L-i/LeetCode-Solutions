class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs.sort(key=lambda x: x[1])

        chain_len = 1
        curr_end = pairs[0][1]

        for i in range(1, len(pairs)):
            left, right = pairs[i]
            if left > curr_end:
                chain_len += 1
                curr_end = right

        return chain_len