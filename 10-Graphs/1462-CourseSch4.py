from collections import defaultdict
from typing import List


# Optimal way(Logic)
# Have a isReachable n*n matrix
# do DFS on every course, and mark (current_course, i) (isReachable[parent][source] = True) in every step via BFS/DFS
# iterate queries and check isReachable

# TC = O(n*(V+E)), SC = O(V+E)
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        n = numCourses
        isReachable = [[False]*n for i in range(n)]
        adj_list = defaultdict(list)
        for u,v in prerequisites:
            adj_list[u].append(v)

        def dfs(source, parent, visited):
            if source in visited:
                return
            
            visited.add(source)
            isReachable[parent][source] = True
            
            if source in adj_list:
                nodes = adj_list[source]
                for node in nodes:
                    dfs(node, parent, visited)
        
        visited = set()
        for i in range(n):
            dfs(i,i,visited)
            visited = set()
        
        res = []
        for u,v in queries:
            res.append(isReachable[u][v])
        
        return res

# Other Attempt
# TC = n*(E+V)+Queries
# Brute force is Q*(E+V) but Q can be anything even 1 mil but n <= 100 so, try to do it the optimal way

# You can do it with normal DFS despite this being Course sch 4, no DFS cycle detection or kahns needed, thats why this is tricky
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:
        adj_list = defaultdict(list)
        for u,v in prerequisites:
            adj_list[v].append(u)
        
        hashset = defaultdict(set)
        def dfs(node, root, visited):
            if node in visited:
                return
            
            visited.add(node)
            hashset[root].add(node)

            
            neighbours = adj_list[node]
            for neighbour in neighbours:
                dfs(neighbour, root, visited)
        
        for i in range(numCourses):
            dfs(i,i, set())
        
        res = []
        for u,v in queries:
            if u not in hashset[v]:
                res.append(False)
            else:
                res.append(True)
        
        return res
            
            
            