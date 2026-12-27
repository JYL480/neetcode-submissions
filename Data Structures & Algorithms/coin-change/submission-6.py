"""
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        dp = [float('inf')] * (amount + 1)
        # base case
        dp[0] = 0



        for a in range(1, amount + 1):
            for c in coins:
                if a - c >= 0:
                    # we trying all the possibilities fr this
                    # add 1 for this coin and he get the dp for the remaing value becuase we dped it aldy
                    dp[a] = min(dp[a], 1 + dp[a-c]) 
        print(dp[amount])
        return dp[amount] if dp[amount] != float('inf') else -1







- This is like a DP for this!! we dont do backatracking, because we can take the DP value instead?
- We will work with subtractng amount until 0....
- Eacht DP will store the min number coins needed

27/12
- So lets steal the idea, where we will subtract from the target until we 
- We will subtract until we get == 0, ir nuyll which we wont be using....
- THis is a dp question....
- we are trying to find the min
- Each amount 1 to amonnt we will have dp for that

"""

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
   
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0 
        
        
        for a in range(1, amount + 1): # We wnat that amount 
            for c in coins:
                if a - c >= 0: # meanign we area still moving, so this bottom up, we armoving from base xcase first ig 
                    # in this case we have 1 - 1, ==0 , this wad wwant then we will store 
                    dp[a] = min(dp[a], 1 + dp[a-c]) # So in this branch we are in or dp[a] from another bnrach somehwere else
        
        return dp[amount] if dp[amount] != float('inf') else -1 







































