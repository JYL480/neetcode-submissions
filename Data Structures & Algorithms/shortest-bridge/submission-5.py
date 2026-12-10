"""
0. This is graph question aldy, will require some form of BFS or DFS type shit yah

1. Return int
Which is to see if we can connect the 2 islands tgt

BFS we can find the shortest bridge required ohhh this is interesting!!!

We need to find the island first 
- Place them in a vist set them 
we will move them Go throught all the visit will be in the first item in the dqueue then we will play with this from there
- addein all from the up down left right rhignty 
        n = len(grid)    
    
        direction = [[-1,0],[1,0],[0,-1],[0,1]] # up down l and r we will use and iterate through the thingy yah
                    
        # Similar to the island question, we will move up down left right iwth this yah for validity
        def isvalid(r, c):
            return  0 <= r < n and 0 <= c < n
            # return false if grid is violated .....

        visit = set() # This will be the first thingy within the deque yah

        def dfs(r, c):
            # have to checkl wehtehr valid 
            # You ending ocnditions
            if not isvalid(r,c):
                return 
            if not grid[r][c]:
                return 
            # adnt hat we have viist
            if (r,c) in visit:
                return 

            # Okay now what! We have do bfs this shit and then add to viist and change to viist yah
            visit.add((r,c))

            for ri, ci in direction:
                dfs(r + ri, c + ci)

        def bfs():
            q = deque(visit)

            res = 0 
            while q:
                level = len(q)
                for _ in range(level):

                    r, c = q.popleft()

                    for ri, ci in direction: # we havenot viist yah ig
                        nr, nc = r + ri, c + ci
                        # we skip invalid, do not reutrn valud
                        if (nr, nc)  in visit or not isvalid(nr,nc):
                            continue
                        # If we reach a q then reutnr
                        if grid[nr][nc] == 1:
                            return res

                        q.append((nr, nc))
                        visit.add((nr,nc))  
                res +=1
        for r in range(n):
            for c in range(n):
                if grid[r][c]:
                    dfs(r,c)
                    return bfs()


- Will do a DFS to get the island 
    - Check for validy
- Will do a BFS to find the shortest path!!
    - BFS will be using a seen set() yah and cehck for validity as well 
"""
from collections import deque
class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        n = len(grid)
        rows, cols = n , n

        seen = set()

        directions = [[-1,0],[1,0],[0,-1],[0,1]] 

        def isvalid(r,c):
            return 0<= r < n and 0 <= c < n

        def dfs(r,c):
            # ending condition
            # not valid and hit water 
            if not isvalid(r,c) or not grid[r][c]:
                return 
            # here valid and hit land mark visited
            
            grid[r][c] = 0

            # Then i will add to the seen here
            seen.add((r,c))

            for dr, dc in directions:
                nr = dr + r 
                nc = dc + c
                dfs(nr, nc)


            
        def bfs(): # here wad
            q = deque(seen) # snapshotof this into a list yah 
            
            count = 0

            while q:
                level_size = len(q)
                for _ in range(level_size):
                    r, c = q.popleft()
                    print(r,c)
                    


                    for dr, dc in directions:
                        nr = dr + r 
                        nc = dc + c
                        if isvalid(nr, nc) and (nr,nc) not in seen:
                            # Then we add to this q
                            
                            # THen we will play with neighbouring here ig 
                            if grid[nr][nc] == 1:
                                return count 
                            q.append((nr,nc))
                            seen.add((nr,nc))

                count += 1

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    dfs(r,c)
                    return bfs()

