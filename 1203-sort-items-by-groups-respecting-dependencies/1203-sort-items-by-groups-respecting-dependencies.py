class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        def toposort(before):
            after = [[] for _ in before]
            for v, earlier in enumerate(before):
                for u in earlier:
                    after[u].append(v)
            need = list(map(len, before))
            ready = [v for v, count in enumerate(need) if not count]
            for u in ready:
                for v in after[u]:
                    need[v] -= 1
                    if not need[v]:
                        ready.append(v)
            return ready if len(ready) == len(before) else []

        group = [g if g >= 0 else m + i for i, g in enumerate(group)]
        before_groups = [[] for _ in range(m + n)]
        for i, g in enumerate(group):
            before_groups[g] += [group[j] for j in beforeItems[i] if group[j] != g]

        items, groups = toposort(beforeItems), toposort(before_groups)
        rank = {g: r for r, g in enumerate(groups)}
        return sorted(items, key=lambda i: rank[group[i]]) if items and groups else []