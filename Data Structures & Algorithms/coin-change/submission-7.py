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

28/12
- How to do this question??? 
- This can be bottom up, with a stored DP , we just want the min
- how do we do this? 
- dp for each amount value....


"""

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float("inf")] * (amount + 1) # + 1 bveause of the 1st 0 dollars...
        dp[0] = 0
        for a in range(amount + 1):
            for c in coins:
                if (a-c) >= 0: # Then we will store over time with min
                    dp[a] = min(dp[a], 1 + dp[a - c])

        return dp[amount] if dp[amount] != float('inf') else - 1
        
























