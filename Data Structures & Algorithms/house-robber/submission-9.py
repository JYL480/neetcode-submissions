"""
class Solution:
    def rob(self, nums: List[int]) -> int:
        

        
        n = len(nums)
        if n ==1:
            return nums[0]
        dp = [0] * n
        dp[0]= nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2, n):
            dp[i] = max(nums[i] + dp[i - 2], dp[i-1])

        return dp[-1]

class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1, rob2 = 0,0

        for num in nums:
            temp = max(num + rob1, rob2)
            rob1 = rob2
            rob2 = temp

        return temp





0. we only want the return max money
- So at each dp we will return the max amount so far compare

- compare between taking this house and -2 away
- Or not take this house and take - 1 instead

- There a solution where we do have to store the thingy

14/12
- This is some DP shit, yah, and this connects to house robber 2 yah 
- We will DP this thingy, we might not have some base cases for this!!

23/12 
- We will dp bottom up wit hthis dp , we we can dont use the sapce, beause we just want the max amount of money!!!

"""

class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1, rob2 = 0,0

        for num in nums:
            temp = max(num + rob1, rob2)
            rob1 = rob2
            rob2 = temp

        # Thwn we will return rob2
        return rob2











  

