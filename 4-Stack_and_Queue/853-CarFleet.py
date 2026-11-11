# HARD QUESTION
# Refer neetcode video first -> https://neetcode.io/solutions/car-fleet
# Zip the position, speed array as step 1
# Traverse the sorted, reversed array (sorted(car_speed_arr)[::-1])
# we need to traverse the reversed arr because the car in front might have formed a fleet and slowed down so, we don't know the actual speed
# so, we traverse it in reverse to find the time taken for each car to reach the target (target-p)/v and then compare the two items of stack and pop the top
# if they intersect
class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        car_speed_arr = [(p, s) for p, s in zip(position, speed)]
        stack = []

        for p, v in sorted(car_speed_arr)[::-1]:
            stack.append((target-p)/v)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        
        return len(stack)


        
        