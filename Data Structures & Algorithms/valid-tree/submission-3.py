class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # if the graph contains no cycles its a tree
        # if we run bfs and at any point run back to something we've visited return False
        # if we get thru the entire tree return True
        if n == 1 and not edges:
            return True
        visited = set()
        q = deque()
        #gotta convert EL to AL to run BFS
        adj = {i: [] for i in range(n)}
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        #now we have an adjecency list
        #we need a root to start our BFS from
        q.append((edges[0][0], -67))
        visited.add(edges[0][0])
        while q:
            curr, parent = q.popleft()
            for neighbor in adj[curr]:
                if neighbor == parent:
                    continue
                if neighbor in visited:
                    return False
                visited.add(neighbor)
                q.append((neighbor, curr))
        return len(visited) == n


        