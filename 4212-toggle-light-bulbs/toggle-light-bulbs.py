from collections import Counter

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        counts = Counter(bulbs)
        return sorted(filter(lambda b: counts[b] % 2, counts))