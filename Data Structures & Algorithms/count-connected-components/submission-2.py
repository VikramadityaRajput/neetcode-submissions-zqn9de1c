class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path compression
                x = parent[x]
            return x

        components = n
        for u, v in edges:
            root_u, root_v = find(u), find(v)
            if root_u != root_v:       # different components -> valid merge
                parent[root_u] = root_v
                components -= 1

        return components