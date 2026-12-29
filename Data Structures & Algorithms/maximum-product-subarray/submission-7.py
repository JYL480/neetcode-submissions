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

29/12
- What is htis ?
We want to find the maximum product array
- When we have positive, it will be good when we keep multplying
- But we have negative, then this will be a DP but we store the - and + 


"""

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # We dont have yo store
        maxn = 1
        minn = 1
        res = float('-inf') 
        for num in nums:
            # We will then have multiply with them and get the min 
            
            temp = maxn*num
            maxn = max(num, maxn*num, minn*num)
            minn = min(num, temp, minn*num)
            res = max(maxn, res)

        return res










