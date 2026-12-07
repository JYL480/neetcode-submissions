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


Both island
"""

from collections import deque
class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        # We have to do both DFS and BFS for this uyah
        n = len(grid) # It is a n x n for this yah 
        visited = set() # THis is for the bfs later

        directions = [[-1,0],[1,0],[0,-1],[0,1]] # u d l r yah 
        def isvalid(r,c):
            return 0<=r<n and 0<= c <n # Return true if valid ,else false


        def dfs(r,c): # I will find the first island first, all of them place in the viisted set() then will pass it into the bfs ;ater
            # Ending condition
            if not isvalid(r,c) or grid[r][c] == 0: # Meaning not valid or if water, we skip
                return

            # Meanign here we will be in the land not visited
            grid[r][c] = 0 # To mark as viisited
            visited.add((r,c))

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                dfs(nr, nc)


        def bfs(): # Nothing here?
            q = deque(visited) # 
            count = 0

            while q:
                level_size = len(q)
                result = []

                for _ in range(level_size):
                    r,c = q.popleft()
                    # Then we will add also check whehter it valid yah 
                    # 
                    # OMg total forge to move up lol
                    # Only add the valid movmenet ones
                    for dr, dc in directions:
                        nr = r + dr
                        nc = c + dc
                        if (nr,nc) in visited or not isvalid(nr,nc):
                            continue
                        # Meaing we can append 
                        if grid[nr][nc] == 1:
                            return count



                        q.append((nr, nc))
                        visited.add((nr,nc))  

                count += 1
  
  
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    dfs(r,c)
        
                    return bfs()

                    











