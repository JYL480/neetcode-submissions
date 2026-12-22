"""

- Note that we are doing a top down recursive DP for this yah 
- Where we will doing some DFS with this yah. seems fun.....


"""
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