"""
0. Same concept, you can either prefix and post fixmethod, 
- Or will just move the limiting hegiht as we want to find the max rain water to be stored. 


4. Pattern?

How do we calucalte the area?
area = min(left or right) - value 
- This is it, 
but when are doing min will be the one that is being moved aldy, 



class Solution:
    def trap(self, height: List[int]) -> int:

        l = 0 
        r = len(height) - 1
        count = 0 
        max_l, max_r = height[l], height[r]

        
        while l < r:            
            if max_l <= max_r:
                l +=1
                max_l = max(max_l, height[l])
                print( max_l - height[l])
                count += max_l - height[l]
                
                
            else:
                r -=1
                max_r = max(max_r, height[r])
                print(max_r - height[r])
                count+=max_r - height[r]
       
        return count
            
- We will move the smaller value and will hvae a max l and max r to count the number of blocks it can store
- Left side will rely on max l to coun the number of blocks we can have 
- Right side will rely on max r to count the number of blocks we can have as well
- Move the smaller value 

"""


class Solution:
    def trap(self, height: List[int]) -> int:

        
        n = len(height)
        l = 0 
        r = n - 1
        maxl, maxr = height[l], height[r] 
        count = 0 
        while l < r:
            if height[l] <= height[r]:
                # left will move first
                l += 1
                maxl = max(maxl, height[l])
                # Then i will count the number of blocks 
                count += (maxl - height[l])
            else:
                r -= 1
                maxr = max(maxr, height[r])
                count += (maxr - height[r])

        return count




        
