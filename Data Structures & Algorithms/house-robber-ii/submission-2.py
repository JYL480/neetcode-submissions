"""
class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.helper(nums[1:]), self.helper(nums[:-1]))
    
    
    def helper(self, nums):
        # basically the same as the wad loh
        rob1 , rob2 = 0 ,0
        for i in range(len(nums)):
            temp = max(rob1 + nums[i], rob2)
            rob1 = rob2
            rob2 = temp

        return rob2
        
- This isnt some dp question but yah loh.....

"""

class Solution:
    def rob(self, nums: List[int]) -> int:
        v = self.helper(nums[1:])
        v2 = self.helper(nums[:-1])
        return max(nums[0],v,v2)
        
    def helper(self,nums):
        rob1, rob2 = 0,0
        for num in nums:
            temp = max(rob2, rob1 + num)
            rob1 = rob2
            rob2 = temp

        return rob2
        