# Pretty simple logic - use max heap(use -ve numbers in heapq)
import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        max_heap = []
        for stone in stones:
            heapq.heappush(max_heap, -1 * stone)
        
        while len(max_heap) > 1:
            a = -1 * heapq.heappop(max_heap) 
            b = -1 * heapq.heappop(max_heap) 

            if a != b:
                heapq.heappush(max_heap, -1 * abs(a-b))
        
        return -1 * max_heap[0] if max_heap else 0

# Call the test function
if __name__ == "__main__":
    s = Solution()
    print(s.lastStoneWeight([2,7,4,1,8,1]))
    print(s.lastStoneWeight([1]))


