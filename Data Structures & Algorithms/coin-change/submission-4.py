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
        
        # okay wtf is this quesiton?

        dp = [float('inf')] * (amount + 1)

        dp[0] = 0 # Here we have this hor


        # We will have some one loop, naur for i in amount to fill up that amount, then we will store return[amount -1]

        for i in range(1, amount+1):
            
            for coin in coins:
                
                if (i - coin) >= 0:
                    dp[i] = min(dp[i], dp[i - coin] + 1) # from the previous
                

        return dp[amount] if dp[amount]!= float("inf") else -1
                



        








