class ProductOfNumbers:

    def __init__(self):
        # Sentinel 1 simplifies dividing when taking the entire active suffix
        self.prefixes = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.prefixes = [1]
        else:
            self.prefixes.append(self.prefixes[-1] * num)

    def getProduct(self, k: int) -> int:
        # Active non-zero stream length after the last 0 is len(self.prefixes) - 1
        if k >= len(self.prefixes):
            return 0
        return self.prefixes[-1] // self.prefixes[-1 - k]