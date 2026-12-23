"""

- Note that we are doing a top down recursive DP for this yah 
- Where we will doing some DFS with this yah. seems fun.....

class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        
        rows = len(matrix)
        cols = len(matrix[0])

        cache = {} # we will store the max length inside here yah 

        def rec(r,c):
            # Ending conditon
            # Here we will do out of bounds 
            if r >= rows or c >= cols:
                return 0 # Meanign it will not have any length sotred

            # Then we will recurse like a dfs, so it not seen yet in tehc cahse
            if (r,c) not in cache: 
                # Then we will go to theo other points as well

                down = rec(r+1, c)
                right = rec(r, c + 1)
                diag = rec(r +1, c + 1)
                
                # We willl init them as 0 first]
                cache[(r,c)] = 0 
                if matrix[r][c] == "1": # Meanign okay top left is 1 then we will check right, down and diag and strore the elnh 
                    max_len = 1 + min(down, right, diag) # Which can be 0 if one of them is 0 

                    cache[(r,c)] = max_len

            # At then end 
            # We will return the maxlen value
            return cache[(r,c)]
        # call them 
        
        rec(0,0)

        return max(cache.values()) ** 2

14/22
- Wtf is this
- We will be doing some dynamic programming with this jawn
- Urm yah and we some recursion of this....


"""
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
        print(cache)
        return max(cache.values())**2


        









