"""

- Note that we are doing a top down recursive DP for this yah 
- Where we will doing some DFS with this yah. seems fun.....

class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:

        rows = len(matrix)
        cols = len(matrix[0])

        cache = {}
        

        def rec(r,c):
            # very simalir to isalnd question, but now we have to see calc the max length we can have 
            # ending condition 
            if r >= rows or c >=cols : # means we are at out of bounds, then we will return 
                return 0 # Here will be 0 

            if (r, c) in cache: # If we have aldy seen it we will return the cacehc value
                return cache[(r,c)]

            # When are here, meaing not seen, we jjust put to 0 first?
            cache[(r,c)] = 0 


            # Then we will pla with the different thingy 
            # Okay now what we will do some recusirion 
            # The rec will return something back 

            right = rec(r, c + 1)
            down = rec(r+1, c)
            diag = rec(r + 1, c + 1) # We will go ghtough all the 3

            # We have to update the thingy     
            # We will only do this when 
            if matrix[r][c] == "1":
                cache[(r,c)] = 1 + min(right, down, diag)  


            # At the end we will return the max of the every thing 
            return cache[(r,c)] # We will return that coord thingy 

        rec(0,0)
        return max(cache.values())**2


14/22
- Wtf is this
- We will be doing some dynamic programming with this jawn
- Urm yah and we some recursion of this....

29/12
- We are doing this with recusrion and some DP thingy
- I looked at the asnwers...

"""
class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        rows = len(matrix)
        cols = len(matrix[0])

        cache = {}

        def rec(r,c):
            # Endingi condition with this revcusirosj 
            if r >= rows or c >= cols:
                return 0 

            # If its in cache?
            if (r,c) in cache:
                # We return taht cache caluea
                return cache[(r,c)]

           
            
            right = rec(r, c + 1)
            diag = rec(r + 1, c +1)
            down = rec(r + 1, c)

            # Then we we will update with min of all 3  # I guess only when == 1

            if matrix[r][c] == "1":
                cache[(r,c)] = 1 + min(right, diag, down)
            else:
                cache[(r,c)] = 0  # For when we got nothign sinside

            return cache[(r,c)]

        # Find the max vlaue 
        rec(0,0)
        return max(cache.values()) ** 2

        








