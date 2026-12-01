class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start_node: int, end_node: int) -> float:
        g = defaultdict(list)
        for (u, v), p in zip(edges, succProb):
            g[u].append((p, v))
            g[v].append((p, u))

        best = [0.0] * n
        best[start_node] = 1.0
        pq = [(-1.0, start_node)]

        while pq:
            prob, u = heapq.heappop(pq)
            prob = -prob
            if u == end_node:
                return prob
            if prob < best[u]:
                continue
            for p, v in g[u]:
                if prob * p > best[v]:
                    best[v] = prob * p
                    heapq.heappush(pq, (-best[v], v))

        return 0.0