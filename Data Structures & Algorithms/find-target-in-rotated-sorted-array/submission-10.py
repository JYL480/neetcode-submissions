"""
0. Searching iwth binary search, How do we do thisyah?

- Same conectp if wea re in the left or right segment, but now got more nuance

4. I thinnk thats the pattern as well, 
you need to whether you are in the left or right segmet


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l = 0
        r = len(nums) - 1

        while l <= r:

            mid = (l + r)//2

            if nums[mid] == target:
                return mid

            if nums[mid] >= nums[l]: # means we are in left segment, treat m largest, l smallest
                if nums[mid] < target or nums[l] > target:
                    l = mid + 1
                else:
                    r = mid - 1
            else:
                if nums[r] < target or nums[mid]> target:
                    r = mid - 1
                else:

                    l = mid + 1
            

        
        print(mid)
        
        return -1

- Same idea with being in or out of the segement 
- Left side will always be bigger than right, unsless it is sorted nicely 
- So once i know i am in a left side num[l] == smallest, nums[mid] = largest
- If i know i am in the right side num[mid] == smallest, nums[r] = largest 
- Then we move accordingly, if we are not inside these range

"""

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l = 0 
        r = n - 1

        while l <= r:
            mid = (l + r) //2
            
            if nums[mid] == target:
                return mid

            # so whether i am in l or r segment
            if nums[mid] >= nums[l]: # means i am in the left segmeent, mid will be biggert
                if nums[mid] < target or nums[l] > target:
                    l = mid + 1
                else:
                    r = mid - 1 
            elif nums[mid] < nums[l]: # hey i am in right side, meaing mdi is smallest, r is biggest

                if nums[mid] > target or nums[r] < target:
                    r = mid - 1
                else:
                    l = mid + 1

        return -1




    
    













