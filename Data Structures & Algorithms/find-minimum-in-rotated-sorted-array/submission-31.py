"""
0. We will do this again yah
- THis wants to us to find in logn and it is sorted so thats good YAY

class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0 
        r = len(nums) - 1

        min_num = float('inf')

        while l <= r:
            # Okay then we will always look to the left
            # edge case when we acuallnicely orderded
            if nums[l] < nums[r]: # nicely ordere
                min_num = min(min_num,nums[l]) # okay now we know we are in teh right sorted protion, we will just use nums[l]
                 # When it is nicelu sorted
                break

            mid = (l + r)//2
            min_num = min(nums[mid], min_num)
            
            if nums[mid] >= nums[l]: # meaing we are in the left side, we want to go the left
                l = mid + 1
            elif nums[mid] < nums[l]: # We are in the right side
                r = mid - 1
        

        return min_num




- You can see a pattern, the right side will always have to smaller one when rotated
- Left side will always be bigger than right when rotated
- WHen its not rotated, the left will be smaller. 
- SO WE WILL ALWAYS compare with teh smaller one yah!!!

- Something liek that yah 
edge case and when we know we are in the right sgement, meanign its nicely sorted when we reduce the search size

"""

class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0 
        r = len(nums) - 1
        min_num = float('inf')



        while l<=r :
            mid = (l + r) //2
            
            if nums[l] < nums[r]:
                min_num = min(min_num, nums[l])

            if nums[mid] >= nums[l]: # meaning i am left hand side, whihc is the bigger side, i dont want , MOVE!
                l = mid + 1
            elif nums[mid] < nums[r]: # I am in the right side... okay smaller, but not the smallest 
                # i ma in the right side, 

                r = mid - 1

                # i am in right side then i will 
            min_num = min(min_num, nums[mid])


        
        return min_num





























