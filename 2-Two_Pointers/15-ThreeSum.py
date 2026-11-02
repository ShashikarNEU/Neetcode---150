# Think this question in two pointers way
# since brute force is n3, we can sort for free(n2)
# then apply for-loop and inside that for-loop, sorted two sum
from ast import List
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = set()
        for i in range(len(nums)):
            third = nums[i]
            s = i+1
            t = len(nums)-1

            while s < t:
                if nums[s] + nums[t] + third > 0:
                    t-=1
                elif nums[s] + nums[t] + third < 0:
                    s+=1
                else:
                    result.add((nums[s],nums[t],third))
                    t-=1
                    s+=1
        
        return [list(num) for num in result]

# This is the solution that you should be aiming for
# you will forget about duplicates, so recall about that
# and for skipping duplicates, you have to be to concerned with it only when adding to the result arr(when sum == 0 case)
# because that's the case, we will add duplicates to the res arr. you also need to skip duplicates on the outer loop also 
# so that we won't do the same work again. For sum < 0, sum > 0, duplicates don't matter because we are not adding them to res arr
# We will manually check them one by one
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            third = nums[i]
            s = i+1
            t = len(nums)-1

            while s < t:
                if nums[s] + nums[t] + third > 0:
                    t-=1
                elif nums[s] + nums[t] + third < 0:
                    s+=1
                else:
                    result.append((nums[s],nums[t],third))
                    t-=1
                    s+=1

                    while s < t and nums[s] == nums[s-1]:
                        s+=1

        
        return [list(num) for num in result]

    
if __name__ == "__main__":
    s = Solution()
    list1 = [-1,0,1,2,-1,-4]
    print(s.threeSum(list1))
                        