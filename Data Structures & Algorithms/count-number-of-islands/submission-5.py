"""
0. Numbe od islands!
- THis will have to some DFS recursion thingy loh.
- in your dfs function you will need to have ending function yah and some boundaries....



4. 


        # Okay this finding island this is imporanta yah
        # We need to do some recusrive DFS as we are just findings all the ones and not the nearest thingy yah 
        rows = len(grid)
        cols = len(grid[0])

        direction = [[-1,0], [1,0],[0,-1],[0,1]]

        count = 0
        def isvalid(r, c):
            # We will have to check whethere they are within the boundaries of the grid yah 
            return 0 <= r < rows and 0 <= c < cols
        

        def dfs(r,c):
            print("ASD")

            # Ending condition first yah 
            if not isvalid(r,c):
                return 
            
            if grid[r][c] == "0":
                return

            # Else then we will makr this as visit
            grid[r][c] = "0"
            # Okay now we have go thorugh the thingy yah 
            for dr, dc in direction:
                nr = r + dr
                nc = c +  dc
                # WE have to mark as visited as well

                dfs(nr, nc)
        
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    # Then we will count +=1
                    count +=1 
                    dfs(r,c)
        
        return count

- Okay now we will have this question yah!!!
- lets do this question yah!!!! HAIZZZ 


22/12 
- Okay lets go through this again, get back in the grind.....
- DFS of this? would make sense right?
- Yeah and we have to create some isvalid and directon helpers for this

"""


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # how to do this question?
        rows = len(grid)
        cols = len(grid[0])

        directions = [[-1,0],[1,0],[0,-1],[0,1]]

        def isvalid(r,c):
            return 0<= r < rows and 0 <= c < cols


        def dfs(r,c):
            # ending condition first
            # which will be what
            if not isvalid(r,c) or grid[r][c] == "0":
                return 

            # Okauy now you will check that it is viiste
            grid[r][c] = "0"

            # Then you will do the thing diections
            for dr, dc in directions:
                nr = r + dr 
                nc = c + dc

                dfs(nr, nc)

            # Yeah this should be it right.......


        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    dfs(r,c)


        return count











        

