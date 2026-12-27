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
- bEcause we possilbe get a full tree or not...... it depdencs by return the value up loh
- Evauuatl we have a full tree

- Height gives use the edges, 
- And the edges will when we add l + r will give us diameter, it has be max yah 

2. Same thing we the answer in found in the middle yah, noot naywwhere else
- we use return the hegihts and update the answer for the wdigteh 

27/12
- The answer comes from the middle
- We are always returning the legnth as something.....
- The answ is in themiddle 
- WE ahave to do some recusrion with this 


"""
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.ans = 0 

        
        def dfs(node):
            # ending condition 
            if not node:
                return 0 

            
            # If here node we will 
            l = dfs(node.left)
            r = dfs(node.right)

            # Then one we ill go all the way down

            self.ans = max(self.ans, l + r)

            return 1 + max(l , r) # we return the ehigte and as we are using the wdith for tha t

        dfs(root)

        return self.ans
     













