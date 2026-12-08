# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
- Okay now lets try all three methiids righ !! Thts cool i think!
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        curr = root
        stack = []
        while stack or curr:
            while curr:
                stack.append(curr)
                curr = curr.left


            curr = stack.pop()

            curr.left, curr.right = curr.right, curr.left

            curr = curr.left


        return root


DFS - Iterative
DFS - Recursive
BFS - Iterative
"""
from collections import deque
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # I bascially can do alll 3 version of DFS and BFS on this!!
        # I will do the BFS one first should be same for bfs
        if not root: 
            return None

        # Then what 
        q = deque([root]) # Snapshot , will always be alist for thisy a
        while q:
            level_size = len(q)
            for _ in range(level_size):
                node = q.popleft()

                # We swap here?
                node.left, node.right = node.right, node.left
                if node.left: 
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

        return root




