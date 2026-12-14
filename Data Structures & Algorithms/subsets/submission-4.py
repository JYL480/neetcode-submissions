"""
0. what is this, they want us to find all possible combinations of things below
- Return the all combinations. We can use backtracking method which involves the use of DFS!! Which allows for undo and etc.....


1. What is 


4. Main ideas
Choose explore undo (backtrack) it will be in a decision treeAll of b
    res = []
        subset = []

        def dfs(i): # We will input in the index
            
            if i >= len(nums): # we have reached the end of all the combi this inorder, we meacns we would back track man in a ninary tree
                res.append(subset.copy())
                return
            # To include on teh left
            subset.append(nums[i])
            dfs(i + 1)
            # backtrack 
            # not to include , right side
            subset.pop()
            dfs(i + 1)

        dfs(0)
        return res


1. We are doing some backtracking wit this append dfs pop dfs something liek that yah 
"""


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # basically all the possible combinastions it can have and it must be unique, this is abckatracking qeistion hohohoho
        # Yesterday i nvr do this let me redderm my slef
        # If you draw it out, we are continoutly moving forth the index for both thtr tight and left
        n = len(nums)
        subset = []
        res =[]

        def dfs(i, subset):
            if i == n:
                res.append(subset.copy())
                return

            # Then we will add and abckatrack
            subset.append(nums[i])
            dfs(i+ 1, subset)
            subset.pop()
            dfs(i +1, subset)

        dfs(0,[])
        return res




