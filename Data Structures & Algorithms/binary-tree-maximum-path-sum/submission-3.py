# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


"""


14/12
- Basically, to update the res, we will imaging splitting because we can get that max path sum if we split in that subtree
- But when we return to parent, we dont split, because only the parent can split......
- WE also have to take note of the of it being negative, we can choose not to take the childrent if it negative 
    - We do this with max(0, leftMax)
"""

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.ans = root.val

        def dfs(node):
            if not node:
                return 0

            maxL = dfs(node.left)
            maxR = dfs(node.right) 
            # for negative num
            maxL = max(maxL, 0)
            maxR = max(maxR, 0)


            self.ans = max(self.ans, node.val + maxL + maxR)
            
            return node.val + max(maxL, maxR)

        dfs(root)

        return self.ans



