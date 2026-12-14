# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
- I think i cam do this one yah
- We are just doing a BFS deque traversal yah which is okay
with a first in first ou tyah thus we will use a dque 

# We are using 
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        res = []

        q = deque([root])

        while q:
            level_size = len(q)
            result = []

            for _ in range(level_size):
                node = q.popleft()
                result.append(node.val)
                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            res.append(result)

        return res

"""

# We are using 
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # Just append the binary tree order with deque, shou db eokay right
        if not root:
            return []
        res = []
        q = deque([root])


        res.append([root.val])
        while q:
            level_size = len(q)
            result = []

            for _ in range(level_size):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                    result.append(node.left.val)
                if node.right:
                    q.append(node.right)
                    result.append(node.right.val)

            res.append(result)

        return res[:-1]


                
















