# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


"""


class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.ans = root.val # it is for the root nde first.........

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



14/12
- Basically, to update the res, we will imaging splitting because we can get that max path sum if we split in that subtree
- But when we return to parent, we dont split, because only the parent can split......
- WE also have to take note of the of it being negative, we can choose not to take the childrent if it negative 
    - We do this with max(0, leftMax)

27/12
- So we only can split once yah 
- That is the deal so we dont split ttake the top 
- We go staright down
- We split and check for the max 
- Dont split and return to parents....

- WE ahve global answer, beceauas the max can be in t


"""

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.ans = float('-inf')

        def dfs(node):
            if not node:
                return 0 

            # now what?
            # We will get left and rugh t
            l = dfs(node.left)
            r = dfs(node.right)
            # We need to know what is max l and max r
            # Because it can be negative so 0 
            maxL = max(0,l)
            maxR = max(0,r)

            # THen waht we split in that local 
            self.ans = max(self.ans, node.val + maxL + maxR)

            # We return nbot split
            return node.val + max(maxL, maxR)

        dfs(root)

        return self.ans


            


