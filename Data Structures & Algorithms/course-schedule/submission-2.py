class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i: [] for i in range(numCourses)}
        indegree = [0] * numCourses
        # use Kahn's algorithm which is BFS
        #instead of a visited set, track how many prereqs it still needs
        # prereq -> course
        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegree[course] += 1

        # Start with EVERY course that has 0 prerequisites
        q = deque([i for i in range(numCourses) if indegree[i] == 0])
        taken = 0

        while q:
            node = q.popleft()
            taken += 1
            for neighbor in adj[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    q.append(neighbor)

        return taken == numCourses