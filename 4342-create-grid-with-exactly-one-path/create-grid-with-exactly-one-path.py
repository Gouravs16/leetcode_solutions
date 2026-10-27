class Solution:
    def createGrid(self, m: int, n: int) -> list[str]:
        # The first row is all free cells ('.') to go all the way right
        grid = ["." * n]
        
        # The remaining rows are blocked ('#') except for the last column ('.') to go down
        for _ in range(1, m):
            grid.append("#" * (n - 1) + ".")
            
        return grid