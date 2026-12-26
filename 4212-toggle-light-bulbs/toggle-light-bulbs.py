class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
       return sorted(filter(lambda b: Counter(bulbs)[b]%2 ==1, set(bulbs)))