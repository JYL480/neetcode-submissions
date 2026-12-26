"""


26/12
- So imagine its like a normal postiive list, then each item will store the cacluation up till now
- But when you have - negative, then you have to store the max and min of the what we have so far
- This is dp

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


