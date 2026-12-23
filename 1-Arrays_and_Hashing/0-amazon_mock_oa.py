# Q1. Prime Day Basket (Medium, ~15 min)

# A customer's cart history is an array categories, where categories[i] is the product category ID of the i-th item they added. 
# Marketing wants the longest contiguous stretch of items that spans at most k distinct categories.

# Return the length of that stretch.

# Input:  categories = [1, 2, 1, 3, 4, 3, 3], k = 2
# Output: 4
# Explanation: [3, 4, 3, 3] has 2 distinct categories.

# Input:  categories = [5, 5, 5], k = 1
# Output: 3

# Constraints: 1 <= n <= 10^5, 0 <= k <= n, category IDs fit in an int.

import heapq
from collections import defaultdict
def prime_day_basket(catergories, k):
    hashMap = defaultdict(int)
    p1, p2 = 0, 0
    max_length, length = 0, 0 

    while p1 < len(catergories):
        hashMap[catergories[p1]]+=1

        while hashMap and len(hashMap) > k:
            hashMap[catergories[p2]] -= 1
            if hashMap[catergories[p2]] == 0:
                del hashMap[catergories[p2]]
            p2 += 1
        
        # this if can be removed i think
        if len(hashMap) <= k:
            length = p1 - p2 + 1
            max_length = max(max_length, length)

        p1 += 1 
    
    return max_length

# Space, Time - n,n

print(prime_day_basket([1, 2, 1, 3, 4, 3, 3], 2))

# Q2. Warehouse Robot (Medium/Hard, ~25 min)

# A robot sits at the top-left cell of an m x n warehouse grid and needs to reach the bottom-right cell. 0 is an open cell and 1 is a shelf.
#  Each step it moves up, down, left or right. It can knock down at most k shelves along the way. Each shelf it knocks down turns that cell into
#  an open cell it can pass through.

# Return the minimum number of steps to reach the destination, or -1 if it can't be done.

# Input:  grid = [[0,1,1],
#                 [1,1,0],
#                 [1,0,0]], k = 1
# Output: -1

# Input:  same grid, k = 2
# Output: 4

# Constraints: 1 <= m, n <= 40, 0 <= k <= m*n, grid[0][0] == grid[m-1][n-1] == 0.

def warehouse_robot(grid, k):
    ROW = len(grid)
    COL = len(grid[0])

    directions = [[1,0],[-1,0],[0,1],[0,-1]]
    visited = set()

    def dfs(row, col, k):
        if grid[row][col] == 1 and k == 0:
            return float('inf')

        if (row, col) in visited:
            return float('inf')
        visited.add((row, col))

        # wrong , can't figure this question out
        if row == ROW - 1 and col == COL - 1:
            return 0

        min_path = float('inf')
        for r,c in directions:
            new_r, new_c = row+r, col+c
            if new_r < 0 or new_c < 0 or new_r >= ROW or new_c >= COL:
                continue
            if grid[new_r][new_c] == 1 and k!=0:
                k-=1
                grid[new_r][new_c] = 0
            
            min_path = min(1 + dfs(new_r, new_c, k), min_path)
        
        visited.pop()
        return min_path
       

# Q3. Loading Docks (Medium, ~20 min)

# Trucks arrive at a fulfillment center. trucks[i] = [arrive, leave] means truck i needs a dock during [arrive, leave). A truck that leaves at time t frees its 
# dock for a truck that arrives at time t.

# Return the minimum number of docks needed so no truck has to wait.

# Input:  trucks = [[0,30],[5,10],[15,20]]
# Output: 2

# Input:  trucks = [[1,4],[2,5],[3,6],[5,7]]
# Output: 3

# Constraints: 1 <= n <= 10^5, 0 <= arrive < leave <= 10^9.

# Follow-up (only if you have time): Now there are exactly d docks. A truck that arrives when all docks are busy waits for the earliest 
# freed dock and keeps its original duration. When several docks are free, it takes the lowest-numbered one. Return the dock that 
# served the most trucks.

def loading_docks(trucks):
    arrive_arr = [arrive for arrive,_ in trucks]
    arrive_arr.sort()

    min_heap = [leave for _, leave in trucks]
    heapq.heapify(min_heap)

    p1 = 0
    docks, max_docks = 0, 0

    while p1 < len(arrive_arr):
        docks += 1
        while min_heap and min_heap[0] <= arrive_arr[p1]:
            docks -= 1
            heapq.heappop(min_heap)
        
        max_docks = max(max_docks, docks)
        
        p1 += 1
    
    return max_docks

print(loading_docks([[1,4],[2,5],[3,6],[5,7]]))

# Q1. Truck Capacity (Medium)

# A warehouse has packages on a conveyor, given as weights in order. Each day, one truck takes packages in order off the 
# conveyor until the next one would go over its capacity. All packages must ship within days days.

# Return the minimum truck capacity that gets everything shipped in time.

# Input:  weights = [4, 8, 5, 1, 7], days = 3
# Output: 12
# Explanation: Day 1: [4, 8], Day 2: [5, 1], Day 3: [7].
# With capacity 11 it takes 4 days.

# Input:  weights = [1, 2, 3], days = 1
# Output: 6

# Constraints: 1 <= days <= n <= 5 * 10^4, 1 <= weights[i] <= 500.

# middle = 13
# nlogS (we are applying binary search on the sum), 1
def truck_cap(weights, days):
    start = max(weights)
    end = sum(weights)
    result = end
    # we put the result to be max capacity and we minize it to find our answer

    while start <= end:
        middle = (start+end)//2

        k_days = 1
        load = 0
        for weight in weights:
            if load + weight > middle:
                k_days += 1
                load = 0
            
            load += weight


        if k_days <= days:
            end = middle - 1
            result = middle
        elif k_days > days:
            start = middle + 1
    
    return result

print(truck_cap([4, 8, 5, 1, 7], 3))

# Q2. Duplicate Signup Detection

# Amazon's fraud team wants to find people who made more than one account. Each signup record looks like:

# [username, deviceId1, deviceId2, ...]

# If two signups share any device ID, they belong to the same person. This carries through chains: if A shares a device with B, and B shares one with C, 
# then A, B and C are all one person. Two signups with the same username but no shared device (directly or through a chain) are different people. 
# Signups that belong to the same person always have the same username.

# For each person, return [username, ...all their unique device IDs in sorted order]. The people can come back in any order.

# Example

# signups = [
#   ["arjun", "d1", "d2"],
#   ["arjun", "d3", "d1"],
#   ["mei",   "d7"],
#   ["arjun", "d9"]
# ]

# Output (any order):
# [
#   ["arjun", "d1", "d2", "d3"],
#   ["mei",   "d7"],
#   ["arjun", "d9"]
# ]

# Constraints

# 1 <= signups.length <= 1000
# 2 <= signups[i].length <= 10
# 1 <= length of each string <= 30
# Usernames are lowercase letters. Device IDs are alphanumeric

            



            





            


