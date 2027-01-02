class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets.sort(reverse=True)
        edges = defaultdict(list)
        for start, end in tickets:
            edges[start].append(end) #now i have an adjacency list with the lexical order in reversde
            #its sitting on the end so it easy to pop off
        res = []
        stack = ["JFK"]
        while (stack):
            curr = stack[-1]
            if edges[curr]: #only adding a node that has somewhere to go
                stack.append(edges[curr].pop())
            else:
                res.append(stack.pop()) #once we've popped off the adj list or nowhere to go add it
        return res[::-1]
        