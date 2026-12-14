# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


"""
- You have to add them tgt to get the returned value wdith tgt i guess. IDKk 
- We will see how this works
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # We have a global vairable to update
        self.ans = 0 

        def dfs(node): # Always the bottom up we will need to find out the ending codniton yah 
            if not node:
                return 0 # Because we gonna + 1 later
            
            left = dfs(node.left)
            right = dfs(node.right)


            # We have to get the width in btwn, because the answer are from here yah 

            self.ans = max(self.ans, left + right)  # Each of the left + right will reutrn something yah 
            return 1 + max(left, right)

        dfs(root)

        return self.ans

            
14/12
- We have check the width, how, do we dothat
- Go the side of DFS recursion, root return the answer
- Or the return + update global, so global will be the answer
    - Because of the global answer this allow us to find the answer within the tree itself......
- Something like that....


"""
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        # Nice heuristic, if we want to add the thingy, have the asnwer from the middle, which is count the 
        self.ans = 0 
        # The hegiht can give is the 
        def dfs(node):
            if not node:
                return 0 
            
            left = dfs(node.left)
            right = dfs(node.right)

            self.ans = max(self.ans , left+right) # We l + r , because each 2 leaf node will give a diameter of 1 + 1.... of 2 right, image the leaf adds to l and r, then you max that
            return 1 + max(left, right) # we are return the height. 

            

        dfs(root)
        return self.ans





