from typing import List


class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)
        orig_adj = [[] for _ in range(n)]
        for i in range(1, n):
            orig_adj[parent[i]].append(i)

        new_parent = parent[:]
        last_seen = [-1] * 26

        def find_parents(u: int) -> None:
            c = ord(s[u]) - ord("a")
            if last_seen[c] != -1:
                new_parent[u] = last_seen[c]

            prev = last_seen[c]
            last_seen[c] = u

            for v in orig_adj[u]:
                find_parents(v)

            last_seen[c] = prev

        find_parents(0)

        new_adj = [[] for _ in range(n)]
        for i in range(1, n):
            new_adj[new_parent[i]].append(i)

        ans = [1] * n

        def calc_sizes(u: int) -> int:
            total = 1
            for v in new_adj[u]:
                total += calc_sizes(v)
            ans[u] = total
            return total

        calc_sizes(0)
        return ans