# works on disconnected graphs also
# because we push the indeg 0 on the start
# for cycle, we indegrees which are not zero after the algo(if its there, return -1)
from collections import defaultdict, deque
class Solution:
    def minimumSemesters(self, n: int, relations: list[list[int]]) -> int:
        adj_list = defaultdict(list)
        in_degree = [0]*(n+1)

        for u,v in relations:
            adj_list[u].append(v)
            in_degree[v]+=1
        
        queue = deque()
        for i in range(1,n+1):
            if in_degree[i] == 0:
                queue.append(i)
        
        queue.append(None)
        res = 1
        while queue:
            node = queue.popleft()

            if not node:
                if queue:
                    queue.append(None)
                    res+=1
            else:
                neighbours = adj_list[node]

                for neighbour in neighbours:
                    in_degree[neighbour]-=1
                    if in_degree[neighbour] == 0:
                        queue.append(neighbour)
                
                adj_list[node] = []
        
        for i in range(1,n+1):
            if in_degree[i] != 0:
                return -1

        return res
                
        
        