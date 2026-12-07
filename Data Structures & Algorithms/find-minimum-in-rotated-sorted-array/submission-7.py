"""
0. We will do this again yah
- THis wants to us to find in logn and it is sorted so thats good YAY


class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        min_val = float('inf')

        while l <= r:
            
            # Edge case, if we somehow that whole thingis sorted left most will be the smallets
            if nums[l] < nums[r]:
                min_val = min(min_val, nums[l])
                print(l, r)
                break
            
            mid = (l + r)//2

            # We will do the thingy here

            min_val = min(nums[mid], min_val)

            if nums[mid]>= nums[l]:
                l = mid + 1
            elif nums[mid] <nums[l]:
                r = mid - 1
            
        
        return min_val


- You can see a pattern, the right side will always have to smaller one when rotated
- Left side will always be bigger than right when rotated
- WHen its not rotated, the left will be smaller. 
- SO WE WILL ALWAYS compare with teh smaller one yah!!!

- Something liek that yah 

"""

class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0 
        r = len(nums) - 1

        min_num = float('inf')

        while l <= r:
            # Okay then we will always look to the left
            # edge case when we acuallnicely orderded
            if nums[l] < nums[r]: # nicely ordere
                min_num = min(min_num,nums[l])
                 # When it is nicelu sorted
                break

            mid = (l + r)//2
            min_num = min(nums[mid], min_num)
            
            if nums[mid] >= nums[l]: # meaing we are in the left side, we want to go the left
                l = mid + 1
            elif nums[mid] < nums[l]: # We are in the right side
                r = mid - 1
        

        return min_num











