class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        longest = 0

        for x in num_set:
            if (x - 1) not in num_set:
                curr = x
                length = 1

                while (curr + 1) in num_set:
                    curr += 1
                    length += 1

                if length > longest:
                    longest = length

        return longest