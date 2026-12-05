from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        total_groups = next_group

        item_graph: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_graph: list[set[int]] = [set() for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                prev_group = group[prev]
                if prev_group != curr_group and curr_group not in group_graph[prev_group]:
                    group_graph[prev_group].add(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(adj, indegree: list[int], count: int) -> list[int]:
            q = deque([node for node in range(count) if indegree[node] == 0])
            order: list[int] = []
            while q:
                node = q.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        q.append(nxt)
            return order if len(order) == count else []

        item_order = topo_sort(item_graph, item_indegree, n)
        if not item_order:
            return []

        group_order = topo_sort(group_graph, group_indegree, total_groups)
        if not group_order:
            return []

        grouped_items: list[list[int]] = [[] for _ in range(total_groups)]
        for item in item_order:
            grouped_items[group[item]].append(item)

        result: list[int] = []
        for gid in group_order:
            result.extend(grouped_items[gid])

        return result