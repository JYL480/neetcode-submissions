"""
0. Wlets try htis 3 sum problem again yah!!

1. What is the intuition for htis!
- You will have a 2 pointer converging left and right 
- You will also have to check for duplicates yah! THis is very implpoprtant!!
- Note that how this 2 poinnter converging works with nums is that we have to sort everythign out yah !!
- It has to be sorted hor!!!! 
- THis is very important!

4. Lets skip to the 4th one yah 


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        nums = sorted(nums)

        for i in range(n - 2): # Here we will have to -2 because we are doing the we need to leave the l and r behind yah 
            if i > 0 and nums[i] == nums[i-1]: # Makes sense to be - 1 because we are doing after the first
                continue

            l = i + 1
            r = n - 1

            while l < r:
                t_sum = nums[i]  + nums[l] + nums[r]

                if t_sum == 0:
                    # Meaning that we will append then find out if there are l and r pairs
                    res.append([nums[i], nums[l], nums[r]])

                    while l < r and nums[l] == nums[l+1]:
                        l +=1

                    # else you will move both l and r because this pair will be used
                    l += 1
                    r -=1

                elif t_sum < 0: # Hence the sorted yah, this works because of that!
                    l +=1 
                elif t_sum > 0:
                    r -=1

        return res
    
- Rmb the list has to bs sorted for this work yah
- We have 2 duplicated checkers for this, one when its accpeted, and one at the start, where we dont want the this i and next i to be the same
-first dulpuicae check is to contune
- 2nd duplciate check is a while yah, because we can have consecutive the same thing

23/12 
- This is a 2 pointer kinda of question yah 
- So we have to deal with this.... 
- And check for duplicates.....
- FO rthis to work we haev to sort it as well
- We wll pick out the first, then 2 poointer the insides


"""

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums) # logn 

        n = len(nums)
        res = []

        for i in range(n - 2): # because we are skpping the first one 
            # We will pick the first to be 
            # Which is wad?
            if i > 0 and nums[i] == nums[i-1]:
                continue

            # Okay now we have the first, we will do the l and r
            l = i + 1
            r = n - 1

            while l < r:
                # We will do the t_)sum
                t_sum = nums[l] + nums[r] + nums[i]
                
                if t_sum == 0: # Then we will add 
                    res.append([nums[l], nums[r] , nums[i]])
                    # Okay we w have to while it because the next few l can be asl oothe sa, 

                    while l < r and nums[l] == nums[l+1]: # Then we will still ocnitnue
                        l += 1
                    # because this pair is aldy used

                    l += 1
                    r -= 1

                if t_sum < 0: # Meaing to smallk, move l up 
                    l += 1

                if t_sum > 0 :
                    r -= 1

        return res 









        




