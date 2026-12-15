class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        result = []

        for r1 in range(m):
            for c1 in range(n):
                if land[r1][c1] == 1:
                    # Expand right to find the bottom-right column c2
                    c2 = c1
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1

                    # Expand down to find the bottom-right row r2
                    r2 = r1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1

                    # Mark the entire farmland rectangle as visited (0)
                    for r in range(r1, r2 + 1):
                        for c in range(c1, c2 + 1):
                            land[r][c] = 0

                    result.append([r1, c1, r2, c2])

        return result