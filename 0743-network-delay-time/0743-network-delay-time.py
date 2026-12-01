from collections import defaultdict
import heapq

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        g = defaultdict(list)
        for u, v, w in times:
            g[u].append((w, v))

        dist = {}
        pq = [(0, k)]
        while pq:
            d, u = heapq.heappop(pq)
            if u in dist:
                continue
            dist[u] = d
            for w, v in g[u]:
                if v not in dist:
                    heapq.heappush(pq, (d + w, v))

        return max(dist.values()) if len(dist) == n else -1