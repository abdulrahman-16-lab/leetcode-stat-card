class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        g = defaultdict(list)
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        
        seen, stack = {source}, [source]
        while stack:
            node = stack.pop()
            if node == destination:
                return True
            for nxt in g[node]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        return False