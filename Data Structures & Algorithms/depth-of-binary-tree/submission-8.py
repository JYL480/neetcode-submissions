# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""

from collections import deque

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        if not root:
            return 0 

        q = deque([(root, 1)])

        max_depth = 0 

        while q:
            for i in range(len(q)):
                node, depth = q.popleft()
                max_depth = max(max_depth, depth)

                if node.left:
                    q.append((node.left, depth + 1))

                if node.right:
                    q.append((node.right, depth + 1))

        return max_depth 
                                
                
14/12
- We want its depth!! So base case will have to return the depth yah
- Rmb that we can use a BFS with this, which is iterative, we can only use the using a dque

"""

from collections import deque

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Almost all the Binary tree question will have to use some form of binary tree thingy....

        # WE can store the depth 
        q = deque([(root, 1)])
        # ending cindition 
        if not root: # base case for this
            return 0

        # So this is a top down kinda, where we pass the 
        #  we can do recusrion with this hsot
        max_d = 0 
        while q:
            level_size = len(q)
            for _  in range(level_size):
                node, depth = q.popleft()
                max_d = max(depth, max_d)
                if node.left:
                    q.append((node.left, depth + 1) )
                if node.right:
                    q.append((node.right, depth + 1))

        
        return max_d

                
        
        

