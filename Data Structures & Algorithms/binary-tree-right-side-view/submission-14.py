# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
0. Now wtf is this!!
- This iimmdialteay when we loo at the riht side, we can think of this a the last item in iterative BFS 

1. What do they want?
- Is to find the right 
- Somehting like that yah 
- Which should be easy to do!

2. edgcase


4. Should be quite simple for this yah


from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        res = []
        q = deque([root])

        while q:
            lvl_size = len(q)
            for _ in range(lvl_size):
                node = q.popleft()

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                
            res.append(node.val)

        return res

14/12
- Just the last item in the of each res of the itrative BFS, simple simple....


27/12
- okay we want to right side veiew of the bst 
- Then we will get the - 1 of that level and ap[pend to res]

"""

from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        res = []

        q = deque([root])

        if not root:
            return []

        while q:
            level_size = len(q)
            for i in range(level_size):
                
                
                node = q.popleft()


                if node and i == level_size - 1: # meanig we are the last item 
                    res.append(node.val)
                

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            
        return res













        
