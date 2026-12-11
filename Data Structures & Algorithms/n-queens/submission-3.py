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
        negDiag = set()
        posDiag = set()
        cols = set()


        grid = [["."]* n for _ in range(n)] # Will have diff pointers inside yah 

        c = 0 
        res = []
        
        # backtracking recusrion of this
        def dfs(r, subset ):
            # ending cintidiotn 
            if r == n:
                res.append(subset.copy())
                return  
            for c in range(n):
                # stopiing condition for this?
                if c not in cols and (r - c) not in negDiag and ( r + c) not in posDiag: # maybe here i will continue
                    # This is valid position
                    # Here weill join the results, because only 1 can be in teh row thenm 
                    # Do i join here?
                    
                    grid[r][c] = "Q"
                    list_str = "".join(grid[r])
                    subset.append(list_str)
       
                    
            
                    # urm if its here then we wll add to sets
                    negDiag.add(r-c)
                    posDiag.add(r + c)
                    cols.add(c)

                    dfs(r + 1, subset)
                    
                    subset.pop()

                    negDiag.remove(r-c)
                    posDiag.remove(r + c)
                    cols.remove(c)
                    grid[r][c] = "."
                    



        dfs(0,[])
        return res
            











