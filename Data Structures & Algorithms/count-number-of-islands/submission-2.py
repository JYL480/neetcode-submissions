"""
0. Numbe od islands!
- THis will have to some DFS recursion thingy loh.
- in your dfs function you will need to have ending function yah and some boundaries....



4. 


        n_rows = len(grid)
        n_cols = len(grid[0])
        
        def dfs(r, c): # Passing 0 indexing yah 
            # You need to indicate your ending condition
            if r < 0 or r >= n_rows or c < 0 or c >= n_cols :
                return 

            # Okay then when you have reached a nothing or water
            if grid[r][c] == "0":
                return 

            else:
                grid[r][c] = "0" # Will make as visited

            dfs(r - 1, c) # up 
            dfs(r + 1, c) # down
            dfs(r, c - 1) #left
            dfs(r, c + 1) # right

            # Call this recusrively loh


        # Then the ouside will go through with a nest for lloop
        count = 0 
        for r in range(n_rows):
            for c in range(n_cols):
                if grid[r][c] == "1":
                    count += 1
                    dfs(r, c)

        return count

"""


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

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


            










