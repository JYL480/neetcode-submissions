"""
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        
        # I will create a matric first
        grid = [["."]* n for i in range(n)]
        
        # Okay got a nice grid
        print(grid)

        # You will have set to ensure that your cols, posdiag negdiag is not used. 
        cols = set()
        posDiag = set()
        negDiag = set()

        res = []

        def backtrack(r): # we are parsing through the rows for this yah!!!
            if r == n: # means we have reached the bttom then we return 
                copy = [ "".join(row) for row in grid]
                res.append(copy)
                return 

            # Then we go through the list
            for c in range(n):
                if c in cols or ( r + c) in posDiag or (r - c) in negDiag:
                    continue

                # Here will appebd def dfs then popo
                # Meaing we place the queneen here
                grid[r][c] = "Q"
                cols.add(c)
                posDiag.add(r + c )
                negDiag.add(r - c)

                backtrack(r + 1)
                
                # If we backtrack revert backl
                grid[r][c] = "."
                cols.remove(c)
                posDiag.remove(r + c )
                negDiag.remove(r - c)

        backtrack(0)
        return res

- There is backtrakcing involved in this!!
- We can check with the sets whether this placement is valid!
- We have to create the grid properly as well!!

"""


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # This is a classic backtrackign question yah!!

        # We will go donw the rows and acrross the cols with a for loop?
        # Idk 
        negD = set()
        posD = set()
        cols = set()

        # Craete the gridd
        grid = [["."] * n for _ in range(n)]
        print(grid) # lol 

        res = []
        # then we will decide if we want to place the queen or not......
        def dfs(r):
            # I guess we can copy to the res ....
            if r == n:
                # Then we will do the copying 
                copy = ["".join(row) for row in grid]
                res.append(copy)
                return

            else:
                for c in range(n):
                    # we place this mf here
                    if c in cols or (r-c) in negD or (r+c) in posD:
                        continue
                    else:

                        # We will add 
                        grid[r][c] = "Q"
                        cols.add(c)
                        negD.add(r-c)
                        posD.add(r+c)
                        # Then we will?
                        dfs(r + 1)

                        grid[r][c] = "."
                        cols.remove(c)
                        negD.remove(r-c)
                        posD.remove(r+c)
        dfs(0)
        return res




































