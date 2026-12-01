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

"""

from collections import deque
class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:

        count = 0 

        n = len(grid)

        visited = set()
        directions = [[-1,0],[1,0],[0,-1],[0,1]]

        def isvalid(r, c):
            return 0 <= r < n and 0<= c < n

        #Urm now wad we will do tjhe DFS
        def dfs(r,c):
            # Return condition fo rhtis yah 
            if not isvalid(r,c) or not grid[r][c] or (r,c) in visited:
                return

            # Then here new and great condition, then we will add to viisted
            visited.add((r,c))

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                # call the dfs to find the island 
                dfs(nr,nc)
            
        def bfs():
            # we dont need the isindeu right
            # We wwill do the normal bfs formula yah 
            q = deque(visited)
            count = 0 


            while q:
                level = len(q)
                res = []
                for _ in range(level):
                    # per level all around teh node with a plus 1 will be in this res. the bridge count will be + 1
                    r,c = q.popleft()
                    
                    # Thene we ill add the indiv yah ' 
                            
                    for dr, dc in directions:
                        nr = r + dr
                        nc = c + dc
                        # valid still got wad, not in viisted?

 

                        if not isvalid(nr,nc) or (nr,nc) in visited:
                            continue
                                                                   # If reach the other island 
                        if grid[nr][nc] == 1: # FKK we always wroking with not false condtion so that they will continue
                            return count

                        q.append((nr,nc))
                        visited.add((nr,nc))
                
                count += 1

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    dfs(r,c)
                    return  bfs()

                







