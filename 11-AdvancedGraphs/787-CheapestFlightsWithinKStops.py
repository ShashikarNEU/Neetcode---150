# First Way to Solve this > Varition of Djikstra
# https://www.youtube.com/watch?v=vWgoPTvQ3Rw

# LC 787: Cheapest Flights Within K Stops
# Dijkstra, heap of (cost, edges, node). First time you pop dst, return cost.

# Skip a pop in 2 cases:

# 1. edges > k  -> SKIP
#    You've used k+1 flights and you're still not at dst. No flights left.
#    Example, k=1: pop B with 2 edges, B != dst -> SKIP

# 2. Costs more AND used more (or equal) edges than an earlier pop of the same node -> SKIP
#    Example, k=3:
#      Earlier: A, cost 5, 1 edge
#      Now:     A, cost 8, 2 edges  -> worse at both, SKIP

#    Costs more but used FEWER edges -> KEEP
#      Earlier: A, cost 5, 3 edges
#      Now:     A, cost 8, 1 edge   -> has stops left, might reach dst, KEEP

# Code:
#   if edges > k or edges >= best_stops[node]:
#       continue
#   best_stops[node] = edges

import heapq
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        adj_list = [[] for _ in range(n)]

        for source, destination, price in flights:
            adj_list[source].append((destination, price))
        
        min_heap = []
        min_heap.append((0, 0, src)) # distance from source, path length from source, starting node
        visited = [float('inf')] * n
        
        while min_heap:
            price_prev, path_length, node = heapq.heappop(min_heap)
           
            # 2 cases considered here
            if path_length - 1 > k or path_length > visited[node]:
                 continue

            if node == dst:
                return price_prev
            
            visited[node] = path_length

            neighbours = adj_list[node]
            for neighbour, price in neighbours:
                    heapq.heappush(min_heap, (price_prev + price, path_length + 1, neighbour))
        
        return -1 # Disconnected graph
    
# Second Way to solve this - Bellman Ford Algo
# Refer Bellmann ford first
# https://neetcode.io/solutions/cheapest-flights-within-k-stops
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] * n
        prices[src] = 0

        for i in range(k + 1):
            tmpPrices = prices.copy()

            for s, d, p in flights:  # s=source, d=dest, p=price
                if prices[s] == float("inf"):
                    continue
                if prices[s] + p < tmpPrices[d]:
                    tmpPrices[d] = prices[s] + p
            prices = tmpPrices
        return -1 if prices[dst] == float("inf") else prices[dst]

# Call the test function
if __name__ == "__main__":
    s = Solution()
    print(s.findCheapestPrice(4, [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], 0, 3, 1))
    print(s.findCheapestPrice(3, [[0,1,100],[1,2,100],[0,2,500]], 0, 2, 1))
    print(s.findCheapestPrice(4, [[0,1,1],[0,2,5],[1,2,1],[2,3,1]], 0, 3, 1))
