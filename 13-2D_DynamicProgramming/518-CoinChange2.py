# Recursion 
# Recursion soln is almost as same as coin change 1, the tricky part is that we will recount similar combinations
# using that appoarch eg like [1,2,2], [2,1,2], [2,2,1] - all same. This is possible if we use for loop from i -> n in every recursion call
# To avoid it, pass index as a argument and do index -> n in every recursion call. This way, we can avoid repeatations(only [1,2,2] will be counted here)
# That's why this problem is 2d DP
# Recursion - with for loop
from typing import List


class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        def coinChange(amount, index):
            if amount == 0:
                return 1
            totalWays = 0
            for i in range(index, len(coins)):
                if amount - coins[i] >= 0:
                  totalWays += coinChange(amount - coins[i], i)
            return totalWays
        return coinChange(amount, 0)

# Recursion - without for loop [Optimal one]
# This recursion is same as combination sum 1 (Backtracking series)
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        def coin_change2(index, target):
            if target == 0:
                return 1
            if index >= len(coins):
                return 0

            take = coin_change2(index, target - coins[index]) if target - coins[index] >= 0 else 0
            skip = coin_change2(index + 1, target)

            return take + skip

        return coin_change2(0, amount)

# Memoization DP
# DP Array has to be mirrored with recursion fn
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        dp = [[-1]*(amount+1) for index in range(len(coins)+1)]

        def coin_change2(index, target):
            if target == 0:
                return 1

            if index >= len(coins):
                return 0
            
            if dp[index][target] != -1:
                return dp[index][target]
            
            a = coin_change2(index, target-coins[index]) if target-coins[index] >= 0 else 0
            b = coin_change2(index+1, target)

            dp[index][target] = a+b
            return dp[index][target]
        
        return coin_change2(0,amount)
        

# Tabulation DP
# We go from base case to the answer
# dp[amount=0][index]= 1 to dp[amount][0]
# index i means from that index, to n-1 for current amount, how many ways?

# We are going from last index to first because we need dp[amount][index+1] in some cases[IMP]
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        dp = [[-1]*(amount+1) for index in range(len(coins)+1)]

        for index in range(len(coins),-1,-1):
            for target in range(amount+1):
                if target == 0:
                    dp[index][target] = 1
                    continue
                
                if index >= len(coins):
                    dp[index][target] = 0
                    continue
                
                a = dp[index][target-coins[index]] if target-coins[index] >= 0 else 0
                b = dp[index+1][target]

                dp[index][target] = a+b
        
        return dp[0][amount]

        
                
# Test cases
if __name__ == "__main__":
    s = Solution()
    print(s.change(5,[1,2,5]))
    print(s.change(3,[2]))
    print(s.change(10,[10]))
    