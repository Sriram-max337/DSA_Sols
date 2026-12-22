class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c = Counter(s)
        char_counts = []

        for count in c.values():
            char_counts.append(count)
        char_counts.sort()
        d = len(char_counts) - k
        rem = max(0, len(char_counts)-k)

        if d <= 0:
            return 0
        else:
            return sum(char_counts[:rem])