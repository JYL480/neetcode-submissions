"""

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = float('-inf')
        c_min, c_max = 1,1 # this is the deafult to mu;tipley 

        for num in nums:
            
            tmp = c_max * num
            c_max = max(num, num* c_min, num*c_max)
            c_min = min(num, num*c_min, tmp)

            # WE are chossing the before yah 
            res = max(c_max, res)

        return res





26/12
- So imagine its like a normal postiive list, then each item will store the cacluation up till now
- But when you have - negative, then you have to store the max and min of the what we have so far
- This is dp

27/12 
- This is a dp quesiton but we can dint store this yah 
- Normally we keep multiplyin and store the intermediate in the DP 
- But here we have minus and a 0, so thingk about -1 x -6 vs 1 x -6 which one is larger.... The latter right, so we always 
have to store -1 or 1, which is hte max or mni of the previous one....... then we max it.........

"""

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = float("-inf")
        minC = 1
        maxC = 1

        for num in nums:
            # We dont have to store anythin intermediate yah
            
            temp = maxC*num
            maxC = max(num, maxC*num, minC*num) # THis will invalidate the 0 here as we are chosing the larget one....
            minC = min(num, temp, minC*num) # again with the same thing.....

            # So it can be both the max and minc
            res = max(res, maxC)
        
        return res











