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


"""

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # Lets do this question again, rmb this is a dp question!
        dp = [float('inf')] * (amount + 1)
        
        dp[0] = 0

        for i in range(1, amount +1): # yes then we will see

            for coin in coins:
                if (i - coin) >= 0: # meaning we can minus, note that we are doing from the ground up yah 
                    dp[i] = min(dp[i], dp[i-coin] + 1) # The current i value or something smaller + 1 of that yah 
        
        return dp[amount] if dp[amount] != float('inf') else -1







