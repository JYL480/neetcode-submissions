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
- You just move the smaller value either the height[l] or r or the maxl or maxr

"""


class Solution:
    def trap(self, height: List[int]) -> int:

        
        n = len(height)

        l = 0 
        r = n - 1

        count = 0 

        maxl, maxr = 0,0
        
        while l < r:
            maxl = max(maxl, height[l])
            maxr = max(maxr, height[r])
            
            # we can either move the max l ir move the nymebr either one is fine 
            if maxl <= maxr: # I will move l up 
                
                water = maxl - height[l]
                print(water)
                count += water
                l += 1
            else:
                water = maxr - height[r]
                count += water
                r -= 1

        return count
        
