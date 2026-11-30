from collections import Counter


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        if n == 0:
            return len(tasks)

        freq = Counter(tasks)
        max_freq = max(freq.values())
        max_count = sum(1 for count in freq.values() if count == max_freq)

        frame_length = (max_freq - 1) * (n + 1) + max_count
        return max(len(tasks), frame_length)