class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())
        excess = len(freq) - k
        if excess <= 0:
            return 0
        return sum(freq[:excess])