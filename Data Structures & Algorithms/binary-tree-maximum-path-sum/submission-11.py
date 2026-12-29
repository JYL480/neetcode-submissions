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

29/12
- What i sthis plan here
- Dont split and return to parantes
- self.ans and split locally to cehck if this is the best answer
- Note for edge cases awhen we have negative values, if there is neegatve we dont take and we just keep as 0...
with a max(0,val) 

"""

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        self.ans = float('-inf')
        # Note that there could be 
        def dfs(node):
            # Endning conditon 
            if not node:
                return 0 # Here we haev nothing 
            
            node_l = dfs(node.left)
            node_r = dfs(node.right)

            # Then we we deal with the edge case
            mleft = max(0, node_l)
            mright = max(0,node_r)

            # we then calcualte the local answer
            im_ans = node.val + mleft + mright
            self.ans = max(self.ans, im_ans)

            return node.val+  max(mleft, mright)

        dfs(root)

        return self.ans



















