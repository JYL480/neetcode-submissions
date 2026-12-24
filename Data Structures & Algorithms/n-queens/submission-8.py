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

24/12 
- How do we solve this 
- It is easy once you know how to cehcl if it is valid or not
- And this is a backtracking hence recusrion quesiton!


"""


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # This is a classic backtrackign question yah!!

        # How to solve the nqueens?

        # We will have to convert it to the 
        # We have to create the gird first.....
        grid = [['.'] * n  for _ in range(n)] # Should be diff pointer....
        # Shold be like ths 
        print(grid)

        pos = set()
        neg = set()
        col = set()

        # We go through the rows and check cols?
        # We will for the cols and move with i for the rows?
        res = []
        def dfs(r):
            # right the otehr ending codtion 
            if r == n: # meaning we are the end
                row = [ "".join(l) for l in grid] # hmm so we can reach to the endo fhte row multple times....
                res.append(row)
                return
            # endingi conditin 
            for c in range(n):
                # ending conditon here?
                if c in col or ( r + c) in pos or ( r- c) in neg:
                    continue # Means not good 
                # we will updat eth queen 
                grid[r][c] = "Q"
                # Else meanign hsi good, then weill update 
                pos.add(r + c)
                neg.add(r - c)
                col.add(c)
                dfs(r + 1)
                pos.remove(r + c)
                neg.remove(r - c)
                col.remove(c)
                grid[r][c] = "."
                
        dfs(0)
        return res


















