class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        #shortest path djikstra's algorithm
        edges = defaultdict(list)
        visited = set() #prevent cycles
        #pull the closest unvisited node
        #use a minheap to store the cheapest node
        #BFS obviously 
        #add starter node to minheap,pop it, add its neighbors +cursum to minheap, restart and pick the minimum value
        for u,v,w in times:
            edges[u].append((v,w)) #just creates an adjacency list

        minHeap = [(0, k)]
        res = 0 
        while minHeap:
            w1, n1 = heapq.heappop(minHeap)
            if n1 in visited:
                continue
            visited.add(n1)
            res = w1 

            for n2, w2 in edges[n1]:
                if n2 not in visited:
                    heapq.heappush(minHeap, (w2 + w1, n2)) #if we havent seen it add the node with its weight
        return res if len(visited) == n else -1